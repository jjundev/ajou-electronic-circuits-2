#### calc-01-mirror-ratio-error: 거울 축퇴 저항과 복사 오차
- **조건:** 축퇴 저항 $R_P$로 복사 전류비를 정하거나 $\lambda\ne0$·유한 $\beta$의 복사 오차를 묻는 전류 거울.
- **규칙:** 전류비 식과 공통 게이트/베이스 루프 전압을 연립해 $R_P$를 구한다.
  - 전류비: $\frac{I_{REF}}{I_1}=\frac{(V_{GS,REF}-V_{TH})^2}{(V_{GS1}-V_{TH})^2}$ 또는 $\exp\left(\frac{V_{BE,REF}-V_{BE1}}{V_T}\right)$
  - 루프: $V_{GS1}=V_{GS,REF}-I_1R_P$, $V_{BE1}-V_{BE,REF}=I_{REF}R_P$ 등
  - 오차: 먼저 $\frac{I_{copy}}{I_{nom}}$(단위 복사면 $\frac{I_{copy}}{I_{REF}}$)를 구하고 $\varepsilon=\frac{I_{copy}-I_{nom}}{I_{nom}}$.
- **패턴:**
  - ❌ 비 없이 $\varepsilon=\frac{I_{nom}-I_{copy}}{I_{copy}}$
  - ✅ $\frac{I_{copy}}{I_{REF}}=\frac{1+\lambda V_{DS,copy}}{1+\lambda V_{DS,REF}}$ → $\varepsilon=\frac{I_{copy}}{I_{REF}}-1$
- **검수:** 전류비와 루프 전압을 함께 세웠고 $\varepsilon$의 부호·분모가 맞는가?
