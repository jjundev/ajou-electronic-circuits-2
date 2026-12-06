import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import review_selection
from review_selection import load_selection, reviewed_selection_path, apply_selection, validate_review


class SelectionTest(unittest.TestCase):
    def test_default_policy_is_v3_and_supports_v2_backward_compat(self):
        self.assertEqual(review_selection.POLICY, 'exam-first-v3')
        self.assertEqual(review_selection.SUPPORTED_POLICIES, ('exam-first-v2', 'exam-first-v3'))

    def test_v3_requires_exam_fit_on_core_and_extra_and_exclude_code_on_in_scope(self):
        candidates = dict(
            catalog_sha256='sha',
            catalog_exam_ids=['2023-1_중간-Q3', '2021-1_중간-Q1'],
            problems=[
                dict(id='2023-1_중간-Q3', kind='기출', used=False),
                dict(id='2021-1_중간-Q1', kind='기출', used=False),
                dict(id='P10.53', kind='장말문제', used=False),
                dict(id='P15.17', kind='장말문제', used=False),
            ],
        )
        manifest = dict(
            selection_policy='exam-first-v3',
            problems=[
                dict(id='2023-1_중간-Q3', kind='기출', priority='core', learning_goals=['차동이득'], estimated_minutes=15),
                dict(id='P10.53', kind='장말문제', priority='extra', learning_goals=['차동이득'], estimated_minutes=15),
            ],
        )
        review = dict(
            policy='exam-first-v3',
            catalog_sha256='sha',
            candidates=[
                dict(id='2023-1_중간-Q3', disposition='selected', scope='in_scope', reason='기출 우선',
                     exam_fit=dict(archetype='circuit_analysis', exam_anchors=['2023-1_중간-Q3'], difficulty_note='반회로 소신호 2단계')),
                dict(id='2021-1_중간-Q1', disposition='excluded', scope='out_of_scope', reason='다른 범위'),
                dict(id='P10.53', disposition='selected', scope='in_scope', reason='미출제 패널 보완',
                     exam_fit=dict(archetype='circuit_analysis', exam_anchors=['2023-1_중간-Q3'], difficulty_note='기출 Q3와 동일한 반회로 호흡')),
                dict(id='P15.17', disposition='excluded', scope='in_scope', reason='극점 궤적 작도 비출제',
                     exclude_code='non_exam_style'),
            ],
            coverage=[dict(goal='차동이득', problem_ids=['2023-1_중간-Q3', 'P10.53'])],
        )
        validate_review(manifest, candidates, review)

        # Missing exam_fit on extra problem must fail (closes the v2 'extra' loophole).
        bad_no_fit = json.loads(json.dumps(review))
        bad_no_fit['candidates'][2].pop('exam_fit')
        with self.assertRaisesRegex(ValueError, 'exam_fit'):
            validate_review(manifest, candidates, bad_no_fit)

        # Unknown exam anchor ID must fail when catalog_exam_ids is non-empty.
        bad_anchor = json.loads(json.dumps(review))
        bad_anchor['candidates'][2]['exam_fit']['exam_anchors'] = ['2099-1_중간-Q9']
        with self.assertRaisesRegex(ValueError, 'exam_anchors'):
            validate_review(manifest, candidates, bad_anchor)

        # In-scope excluded item without exclude_code must fail.
        bad_exclude = json.loads(json.dumps(review))
        bad_exclude['candidates'][3].pop('exclude_code')
        with self.assertRaisesRegex(ValueError, 'exclude_code'):
            validate_review(manifest, candidates, bad_exclude)

    def test_v3_limits_textbook_concept_essay_to_at_most_one_when_no_exam_essay(self):
        candidates = dict(
            catalog_sha256='sha',
            catalog_exam_ids=['2021-1_중간-Q1'],
            problems=[
                dict(id='2021-1_중간-Q1', kind='기출', used=False),
                dict(id='P9.37', kind='장말문제', used=False),
                dict(id='P9.18', kind='장말문제', used=False),
            ],
        )
        # Cannot add textbook concept_essay when an exam concept_essay is already selected.
        manifest_both = dict(
            selection_policy='exam-first-v3',
            problems=[
                dict(id='2021-1_중간-Q1', kind='기출', priority='core', learning_goals=['동기'], estimated_minutes=10),
                dict(id='P9.37', kind='장말문제', priority='extra', learning_goals=['동기'], estimated_minutes=10),
            ],
        )
        review_both = dict(
            policy='exam-first-v3',
            catalog_sha256='sha',
            candidates=[
                dict(id='2021-1_중간-Q1', disposition='selected', scope='in_scope', reason='서술 기출',
                     exam_fit=dict(archetype='concept_essay', exam_anchors=['2021-1_중간-Q1'], difficulty_note='20점 서술형')),
                dict(id='P9.37', disposition='selected', scope='in_scope', reason='중복 서술',
                     exam_fit=dict(archetype='concept_essay', exam_anchors=['2021-1_중간-Q1'], difficulty_note='동기 서술')),
            ],
            coverage=[dict(goal='동기', problem_ids=['2021-1_중간-Q1', 'P9.37'])],
        )
        with self.assertRaisesRegex(ValueError, 'concept_essay'):
            validate_review(manifest_both, candidates, review_both)

        # Cannot select two textbook concept_essay problems even if exam essay is out of scope.
        manifest_two = dict(
            selection_policy='exam-first-v3',
            problems=[
                dict(id='P9.37', kind='장말문제', priority='core', learning_goals=['동기'], estimated_minutes=10),
                dict(id='P9.18', kind='장말문제', priority='extra', learning_goals=['동기'], estimated_minutes=10),
            ],
        )
        review_two = dict(
            policy='exam-first-v3',
            catalog_sha256='sha',
            candidates=[
                dict(id='2021-1_중간-Q1', disposition='deferred', scope='out_of_scope', reason='미수업 포함', missing_concepts=['차동쌍']),
                dict(id='P9.37', disposition='selected', scope='in_scope', reason='동기1',
                     exam_fit=dict(archetype='concept_essay', exam_anchors=['2021-1_중간-Q1'], difficulty_note='서술 1')),
                dict(id='P9.18', disposition='selected', scope='in_scope', reason='동기2',
                     exam_fit=dict(archetype='concept_essay', exam_anchors=['2021-1_중간-Q1'], difficulty_note='서술 2')),
            ],
            coverage=[dict(goal='동기', problem_ids=['P9.37', 'P9.18'])],
        )
        with self.assertRaisesRegex(ValueError, 'concept_essay'):
            validate_review(manifest_two, candidates, review_two)

    def test_load_selection_accepts_both_v2_and_v3(self):
        with tempfile.TemporaryDirectory() as tmp:
            for pol in ('exam-first-v2', 'exam-first-v3'):
                path = Path(tmp) / f'{pol}.json'
                value = dict(schema_version=2, policy=pol, workload=dict(estimated_minutes=10),
                             problems=[dict(id='A', priority='core', learning_goals=['이득'],
                                            estimated_minutes=10, subpart_count=1)])
                path.write_text(json.dumps(value), encoding='utf-8')
                loaded = load_selection(path, ['A'])
                self.assertEqual(loaded['policy'], pol)
    def test_order_and_metadata_are_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'selection.json'
            value = dict(schema_version=2, policy='exam-first-v2', workload=dict(estimated_minutes=20),
                problems=[dict(id=pid, priority='core', learning_goals=['이득'],
                               estimated_minutes=10, subpart_count=1) for pid in ['A', 'B']])
            path.write_text(json.dumps(value), encoding='utf-8')
            loaded = load_selection(path, ['A', 'B'])
            data = apply_selection(dict(meta={}, problems=[dict(id='A'), dict(id='B')]), loaded)
            self.assertIn('핵심', data['problems'][0]['review_workload_label'])
            with self.assertRaises(ValueError):
                load_selection(path, ['B', 'A'])
            value['problems'][0]['estimated_minutes'] = True
            path.write_text(json.dumps(value), encoding='utf-8')
            with self.assertRaises(ValueError):
                load_selection(path, ['A', 'B'])

    def test_answer_requires_same_approved_selection_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            path = repo / '.assets/selection.json'
            path.parent.mkdir()
            path.write_text('{}', encoding='utf-8')
            overlay = dict(source_inputs={'.assets/selection.json': hashlib.sha256(path.read_bytes()).hexdigest()})
            self.assertEqual(reviewed_selection_path(overlay, repo), path)
            path.write_bytes(path.read_bytes() + b'\n')
            with self.assertRaises(ValueError):
                reviewed_selection_path(overlay, repo)
            with self.assertRaises(ValueError):
                reviewed_selection_path(dict(source_inputs={}), repo, path)

    def test_unknown_policy_and_duplicate_ids_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'selection.json'
            path.write_text(json.dumps(dict(schema_version=2, policy='future', problems=[])), encoding='utf-8')
            with self.assertRaises(ValueError):
                load_selection(path, [])
