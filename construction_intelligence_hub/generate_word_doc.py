from docx import Document

doc = Document()

doc.add_heading('Construction Intelligence Hub', level=0)

doc.add_heading('Abstract', level=1)
doc.add_paragraph(
    'Construction Intelligence Hub is a Streamlit-based dashboard designed for construction project teams to '
    'monitor cost estimation, project analytics, risk assessment, labour management, and AI-assisted decision support. '
    'The application blends traditional rule-driven construction calculations with local large language model (LLM) '
    'capabilities powered by Ollama, ensuring that sensitive project data remains on the user’s machine while enabling '
    'insightful natural language summaries, recommendations, and document analysis.'
)

doc.add_heading('Problem Statement', level=1)
doc.add_paragraph(
    'Construction projects face multiple coordination challenges: cost overruns, uncertain material and labour needs, '
    'schedule risk, and the need to interpret specifications quickly. Teams often lack an integrated tool that combines '
    'estimation, analytics, and AI guidance in one interface. Additionally, relying on cloud-based AI raises concerns around '
    'data privacy and local accessibility for field teams or sensitive project documents.'
)

doc.add_heading('Technologies Used', level=1)
tech = doc.add_paragraph()
tech.add_run('Frontend / UI: ').bold = True
tech.add_run('Streamlit')
tech = doc.add_paragraph()
tech.add_run('Backend / Python: ').bold = True
tech.add_run('Python 3.10+ with modules such as pandas, NumPy, Plotly, requests, PyPDF2')
tech = doc.add_paragraph()
tech.add_run('LLM Integration: ').bold = True
tech.add_run('Ollama local LLM server with llama3.1 or other downloaded models')
tech = doc.add_paragraph()
tech.add_run('Persistence / Data: ').bold = True
tech.add_run('CSV-backed storage for labour and attendance via utils/data_store.py')
tech = doc.add_paragraph()
tech.add_run('Document Handling: ').bold = True
tech.add_run('PyPDF2 for PDF text extraction and Python file upload support in Streamlit')

doc.add_heading('Application Structure', level=1)
doc.add_paragraph(
    'The app is organized as a Streamlit multi-page dashboard. The main entry point is app.py, which routes the user '
    'to modules under modules/ and includes the Ollama connection status indicator in the sidebar. Core modules include cost estimation, comparison, analytics, risk analysis, labour and attendance, and an AI assistant.'
)

doc.add_heading('How Ollama is Integrated', level=1)
doc.add_paragraph(
    'Ollama is integrated through a lightweight HTTP wrapper in utils/ollama_client.py. This wrapper communicates '
    'with a locally running Ollama API server on http://localhost:11434 and exposes helper functions for connectivity checks, '
    'model listing, text generation, and multi-turn chat.'
)
doc.add_paragraph('• check_ollama_running()', style='List Bullet')
doc.add_paragraph('• list_models()', style='List Bullet')
doc.add_paragraph('• generate(prompt, model, system, temperature)', style='List Bullet')
doc.add_paragraph('• chat(messages, model, temperature)', style='List Bullet')
doc.add_paragraph(
    'The wrapper uses the Ollama REST endpoints /api/tags, /api/generate, and /api/chat. '
    'If Ollama is unreachable, the application disables AI-only features and displays a warning.'
)

doc.add_heading('Model Usage and Local Workflow', level=1)
doc.add_paragraph(
    'The default model is set to llama3.1, but the app also retrieves available models from Ollama via list_models(). '
    'Users can select a model from the dropdown in AI-enabled modules when Ollama is running. '
    'The recommended setup is to run ollama serve in a separate terminal and pull a model such as ollama pull llama3.1.'
)
doc.add_paragraph(
    'This local LLM approach keeps inference on-device and eliminates the need for cloud API keys, making the app better suited '
    'for confidential construction documents and offline-capable workflows.'
)

doc.add_heading('AI-Enabled Modules', level=1)
doc.add_paragraph('The following modules use Ollama for natural language generation or chat:')
for module, description in [
    ('modules/ai_assistant.py', 'Chat assistant and document analyzer for uploaded specs and RFPs.'),
    ('modules/estimation.py', 'AI narrative summary of cost estimates.'),
    ('modules/compare.py', 'AI recommendation for comparing construction options.'),
    ('modules/risk.py', 'AI risk mitigation notes based on slider-based risk scoring.'),
    ('modules/equipment.py', 'Equipment planning recommendations.'),
    ('modules/project_management.py', 'Project planning guidance.'),
    ('modules/worker_management.py', 'Workforce guidance and productivity suggestions.'),
    ('modules/material_management.py', 'Material waste reduction and procurement guidance.'),
    ('modules/site_monitoring.py', 'Site operations guidance and weather response planning.'),
    ('modules/reports.py', 'Executive report summary drafting.'),
    ('modules/safety_monitoring.py', 'Safety action and incident prevention advice.'),
    ('modules/settings.py', 'Configuration and setup guidance.'),
]:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(f'{module}: {description}')

doc.add_heading('Ollama Integration Details', level=1)
doc.add_paragraph('The AI integration follows this pattern across modules:')
for step in [
    'The app calls check_ollama_running() before any Ollama API call to verify the server is available.',
    'Modules call list_models() to populate a model selection dropdown where appropriate.',
    'User prompts are built with context-specific instructions and passed to generate() for single-shot text completion.',
    'The AI assistant uses chat() with a system prompt and message history to support multi-turn chat.',
    'Responses from Ollama are rendered directly in the Streamlit page, and warnings are shown when Ollama is unavailable.',
]:
    p = doc.add_paragraph(style='List Number')
    p.add_run(step)

doc.add_heading('Sample Ollama Request Flow', level=1)
doc.add_paragraph('For a document analysis request, the flow is:')
for line in [
    'User uploads a PDF or text file in the AI Assistant tab.',
    'The app extracts text with PyPDF2 and builds a prompt with a summary request.',
    'The app calls generate(prompt, model=model) against the local Ollama server.',
    'The returned summary is displayed in the Streamlit interface.',
]:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(line)

doc.add_heading('Setup and Run Instructions', level=1)
doc.add_paragraph('1. Install dependencies from requirements.txt.')
doc.add_paragraph('2. Start Ollama in a separate terminal: ollama serve.')
doc.add_paragraph('3. Pull at least one model: ollama pull llama3.1.')
doc.add_paragraph('4. Run the app with streamlit run app.py and open the browser at http://localhost:8501.')

doc.add_heading('Benefits of This Design', level=1)
doc.add_paragraph(
    '• Local AI inference without cloud data exposure.\n'
    '• Modular architecture with clear separation between UI, data logic, and AI integration.\n'
    '• Extensible Ollama wrapper that can support additional models or prompt styles.\n'
    '• The ability to add more construction analytics modules while reusing the same local AI infrastructure.'
)

doc.save('Construction_Intelligence_Hub_Documentation.docx')
print('Created Construction_Intelligence_Hub_Documentation.docx')
