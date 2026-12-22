# 대한민국 2022 개정 교육과정 온톨로지

**DASOMX 연구 공개판 v1.0.0**  ·  Korea’s 2022 Revised National Curriculum as a research knowledge graph

성취기준에서 학습 요소와 교수 전략을 거쳐 평가 과제까지 연결한 연구용 RDF 데이터입니다. 예를 들어 `4수04-01`을 조회하면 자료 수집, 그래프 표현, 그래프 해석을 각각 어떻게 평가할 수 있는지 판본별로 비교할 수 있습니다.

[데이터 다운로드 · education.nt.gz](https://github.com/dasomx/korea-education-ontology/releases/download/v1.0.0/education.nt.gz) · [릴리스](https://github.com/dasomx/korea-education-ontology/releases/tag/v1.0.0) · [파일 무결성 정보](manifest.json) · [SPARQL 예제 14개](queries/)

## 라이선스

| 자료 | 이용 조건 |
|---|---|
| 온톨로지, RDF 데이터, SHACL, 문서 | [CC BY 4.0](LICENSE) · 출처와 라이선스를 표시하고 수정 시 변경 사실을 밝혀 주세요. |
| Python 코드와 SPARQL 예제 | [MIT](LICENSES/MIT.txt) · 저작권 및 허가 고지를 유지해 주세요. |

두 범주 모두 상업적 이용과 수정이 가능합니다. DASOMX가 권리를 보유한 부분에 적용되며, 공개된 v1.0.0도 포함합니다. [적용 범위, 원자료 권리 및 출처 표시 예시](LICENSING.md)를 확인하세요.

## 시작하기

공개본 **5,220,674 트리플**을 gzip으로 압축한 N-Triples 파일 하나에 담았습니다. Python 3.9 이상에서 다음 명령으로 내려받아 해시, 트리플 수, 연결 상태를 확인할 수 있습니다. 메모리에서 전체 그래프를 읽으므로 여유 메모리가 있는 환경을 권장합니다.

```sh
git clone https://github.com/dasomx/korea-education-ontology.git
cd korea-education-ontology
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
curl -fL https://github.com/dasomx/korea-education-ontology/releases/download/v1.0.0/education.nt.gz -o education.nt.gz
.venv/bin/python check.py
.venv/bin/python check.py queries/03_math.rq
```

다른 RDF 저장소에서는 압축을 풀고 N-Triples로 가져오세요. [OWL 어휘](ontology/schema.ttl), [기존 차시 어휘](ontology/legacy.ttl), [SHACL 제약](ontology/shapes.ttl)은 별도 파일입니다. 예제 질의는 기본 그래프에서 실행합니다.

```sparql
PREFIX k: <https://example.org/k22/>
SELECT ?edition ?focus ?prompt WHERE {
  ?statement k:notation "4수04-01" ; k:edition ?edition .
  ?element k:ofStatement ?statement ; k:focus ?focus .
  ?task k:assesses ?element ; k:prompt ?prompt .
}
ORDER BY ?edition ?focus
```

## 데이터 범위

| 자료 | 기준 후보 | 학습 요소 후보 |
|---|---:|---:|
| 별책 5~19 일반 교과 등 | 3,492 | 7,776 |
| 별책 20~22 과학·체육·예술 계열 | 966 | 2,055 |
| 별책 23~39 전문교과 | 48,251 | 73,582 |
| 별책 41 한국어 | 288 | 535 |
| 2026-1호 포함 학교급 합본 | 3,507 | 7,810 |
| 합계 | **56,504** | **91,758** |

[교육부 고시 제2022-33호와 붙임 자료](https://www.moe.go.kr/boardCnts/viewRenew.do?boardID=141&boardSeq=93458&lev=0&m=040401&opType=N&s=moe) 별책 41권에서 본문 문단을 추출했습니다. 총론과 학교급 합본, 창의적 체험활동은 문단과 해당 구조로 반영했습니다. 별책 41은 고시가 준용한 제2017-131호입니다. [별책 목록과 해시](documents.json), [국가교육과정정보센터 합본 출처](pdf-sources.json)에서 판본을 확인할 수 있습니다.

합계는 **판본과 출처별 기록 수**입니다. 반복되는 공통 과목과 같은 코드의 다른 문구를 구별하려면 코드와 함께 문서, 과목, 출처 위치를 확인하세요. 문단 번호는 HWP 텍스트 추출 순번입니다. 수식·도판·표 병합 구조와 개정 이력은 원문 확인이 필요합니다.

## 10개 계층

| 계층 | 그래프에서 확인할 내용 |
|---|---|
| 교육제도 | 학교급, 학년군, 자체 편성 학기 |
| 교육과정 | 별책, 문단, 기준, 내용 체계와 유래 |
| 지식 | 용어 후보와 일부 SKOS 상하 관계 |
| 역량 | 수행, 핵심역량, 가치·태도 후보 |
| 학습경로 | 선수 728건, 교과 연계 42,253건, 복습 9,454건의 가설 |
| 교수학습 | 전략 8종, 예상 오류와 교정 방안 |
| 교육콘텐츠 | 학습 카드 91,758개 및 편성·자료 연결 |
| 평가 | 템플릿 과제 91,753건과 연구 과제 5건 |
| 학습자 | 가상 학습자 5명의 응답 및 상태 예시 |
| 적응형 학습 | [모의 추천 규칙](adaptive.py)과 시나리오 |

## 검증과 한계

Codex를 활용해 모델과 변환 규칙을 설계했습니다. 대량 변환은 Kiwi 한국어 형태소 분석과 Python 규칙으로 수행했습니다. 선수·교과 연계는 공통 용어와 출현 빈도 등을 이용한 후보입니다. [표본 23건](results/agreement.csv)에서 기존 연구 주석과 자동 분석의 표기 일치는 대상 21/34, 수행 49/56이었습니다. 규칙 수정에도 사용한 표본으로 독립 시험 자료는 아닙니다.

[공개본 검사 결과](results/check.json)는 공개 데이터의 구조와 질의 실행 결과입니다. 교육부가 인증한 자료가 아니며, 실제 학생의 숙달 판정이나 이수 제한에 사용하기 전에는 교과 전문가 검토와 별도의 실증이 필요합니다.

연구 원본에서 회사 제작 문항·예시답·피드백과 내부 미디어 파일 정보 등 14,416개 트리플을 제외했습니다. 자료와 차시의 연결은 유지했습니다. 영상과 실제 학생 개인정보는 포함하지 않습니다. 연구용 URI는 example.org를 사용합니다.
