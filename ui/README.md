Prototype UI (React + Vite)

Commands:
- npm create vite@latest ui -- --template react
- cd ui && npm i && npm i maplibre-gl
- npm i axios
- npm run dev

Screens to build:
- Start: call POST /api/jobs/start
- Model/Edit: fetch recipe JSON, allow edits, POST /api/jobs/calc-from-recipe
- Outcomes: show total and per_process
- Map: plot processes with labels from per_process and basic geocoded positions


