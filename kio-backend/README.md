### 실행방법

`uv run fastapi dev`

### 환경 변수 (`.env`)

| 이름                                                   | 설명                                              |
| ------------------------------------------------------ | ------------------------------------------------- |
| `JWT_SECRET`, `ADMIN_SIGNUP_CODE`                      | 관리자 로그인 토큰 / 관리자 가입 코드             |
| `FRONTEND_URL`, `ADMIN_URL`                            | CORS 허용 주소 (기본 5173 / 5174)                 |
| `OLLAMA_BASE_URL`, `OLLAMA_MODEL`, `OLLAMA_KEEP_ALIVE` | LLM 서버 주소 / 모델 / 모델을 메모리에 두는 시간 (기본 30m) |
| `WHISPER_MODEL_SIZE`, `WHISPER_DEVICE`, `WHISPER_COMPUTE_TYPE` | 음성 인식 모델 크기 / 장치(GPU) / 연산 방식 |
| `TTS_VOICE`, `TTS_RATE`                                | 음성 출력 목소리 / 속도                           |

### 평가

`uv run python -m eval.run_eval` — 주문 추출·장바구니·되묻기·추천 규칙 평가 (결과는 `eval/report.json`)

`uv run python -m eval.sim_elder` / `sim_crowd` / `sim_fuzz` — 손님 유형별 시뮬레이션
