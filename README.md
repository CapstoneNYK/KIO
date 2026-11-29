# KIO

음성으로 주문하고 결제까지 도와주는 키오스크 도우미 AI

### 기간

2026.03.09 ~ 2026.11.30

### 팀원

| 이나영                                                                                              | 박유경                                                                                       |
| --------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| [![이나영](https://avatars.githubusercontent.com/u/160034314?v=4)](https://github.com/lnylnylnylny) | [![박유경](https://avatars.githubusercontent.com/u/169133003?v=4)](https://github.com/pyk60) |

### 기술 스택

<table>
  <tr>
    <th width="33%" align="center">Frontend</th>
    <th width="33%" align="center">Backend</th>
    <th width="33%" align="center">AI</th>
  </tr>
  <tr>
    <td align="center">
      <img src="https://img.shields.io/badge/react-%2320232a.svg?style=for-the-badge&logo=react&logoColor=%2361DAFB"><br>
      <img src="https://img.shields.io/badge/vite-%23646CFF.svg?style=for-the-badge&logo=vite&logoColor=white"><br>
      <img src="https://img.shields.io/badge/tailwindcss-%2338B2AC.svg?style=for-the-badge&logo=tailwind-css&logoColor=white"><br>
      <img src="https://img.shields.io/badge/typescript-%23007ACC.svg?style=for-the-badge&logo=typescript&logoColor=white">
    </td>
    <td align="center">
      <img src="https://img.shields.io/badge/fastapi-009688.svg?style=for-the-badge&logo=fastapi&logoColor=white"><br>
      <img src="https://img.shields.io/badge/sqlite-003B57.svg?style=for-the-badge&logo=sqlite&logoColor=white"><br>
      <img src="https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54">
    </td>
    <td align="center">
      <img src="https://img.shields.io/badge/ollama-000000.svg?style=for-the-badge&logo=ollama&logoColor=white"><br>
      <img src="https://img.shields.io/badge/langchain-1C3C3C.svg?style=for-the-badge&logo=langchain&logoColor=white"><br>
      <img src="https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54">
    </td>
  </tr>
</table>

- **LLM**: Ollama `qwen2.5:7b-instruct` (규칙으로 처리하지 못한 말만 보조로 사용)
- **음성 인식(STT)**: faster-whisper / **음성 출력(TTS)**: edge-tts
- **관리자 페이지**: React + Vite + Tailwind + Recharts (`kio-admin`)

### 규칙 정리

1. 함수 선언
   - 화살표 함수 (Arrow Function) 사용
2. 폴더명
   - 소문자 + kebab-case
3. 컴포넌트 파일명
   - 대문자 + PascalCase
   - 컴포넌트의 폴더명과 동일하게 작성
4. 유틸함수 파일명
   - 소문자 + camelCase

### 커밋 메시지

- feat: 새로운 기능 추가
- fix: 버그 수정
- docs: 문서 수정
- refactor: 코드 리팩토링

### 폴더 구조 요약

| 폴더 이름       | 역할                                               |
| --------------- | -------------------------------------------------- |
| `kio-frontend/` | 손님용 키오스크 화면 (React, 포트 5173)            |
| `kio-admin/`    | 관리자 페이지 (메뉴·할인·주문·통계, 포트 5174)     |
| `kio-backend/`  | FastAPI 서버 (음성 인식, 대화 처리, 주문·관리자 API) |

#### kio-frontend / kio-admin (`src/`)

| 폴더 이름     | 역할                        |
| ------------- | --------------------------- |
| `api/`        | API 요청 관련 코드          |
| `assets/`     | 이미지, 아이콘 등 정적 자원 |
| `components/` | 재사용 가능한 UI 컴포넌트   |
| `data/`       | 정적 데이터                 |
| `pages/`      | 라우팅되는 페이지 컴포넌트  |
| `utils/`      | 유틸리티 함수               |
| `store/`      | 상태 관리 관련 코드         |
| `types/`      | TypeScript 타입 정의        |

#### kio-backend

| 폴더 이름     | 역할                                                       |
| ------------- | ---------------------------------------------------------- |
| `ai/`         | 말 → 주문 처리 (STT 보정, 의도 분류, 주문·장바구니·되묻기) |
| `app/admin/`  | 관리자 API, 메뉴·주문·할인 DB (SQLite)                     |
| `app/voice/`  | 음성 인식(STT)·음성 출력(TTS) API                          |
| `app/coupon/` | 쿠폰 바코드 API                                            |
| `data/`       | 로그·보정 사전 등 데이터                                   |
| `eval/`       | 평가 코드와 시뮬레이션                                     |
