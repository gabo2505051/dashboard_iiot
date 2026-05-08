---
name: industrial-dashboard-gen
description: >
  Generates interactive dashboard code with Streamlit and Tailwind CSS. Triggers when the user asks to build a dashboard, monitoring UI, or plant visualization.
---
# Industrial Dashboard Generator

## Quick Start
```bash
cp .agents/skills/industrial-dashboard-gen/scripts/streamlit_template.py ./app.py
streamlit run app.py
```

## Procedural Workflow
1. Identify the KPIs the user wants to monitor.
2. Copy the `streamlit_template.py` to the working directory.
3. Instruct the user on how to run Streamlit.
