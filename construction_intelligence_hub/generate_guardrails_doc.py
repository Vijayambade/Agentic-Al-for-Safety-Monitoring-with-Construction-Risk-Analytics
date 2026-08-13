import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_code_block(doc, code_text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    # Give it a light gray color to make it look like a code block
    run.font.color.rgb = RGBColor(50, 50, 50)
    return p

def create_document():
    doc = Document()
    
    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    # Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(36)
    title_p.paragraph_format.space_after = Pt(6)
    
    run_title = title_p.add_run("CONSTRUCTION INTELLIGENCE HUB\n")
    run_title.font.name = 'Arial'
    run_title.font.size = Pt(26)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(31, 78, 121) # Dark blue/steel
    
    run_subtitle = title_p.add_run("AI Assistant Guardrail System Specification")
    run_subtitle.font.name = 'Arial'
    run_subtitle.font.size = Pt(16)
    run_subtitle.font.italic = True
    run_subtitle.font.color.rgb = RGBColor(100, 100, 100)
    
    doc.add_paragraph("\n" * 3)
    
    # Metadata Box (using a simple paragraph with indents and bold runs)
    meta_p = doc.add_paragraph()
    meta_p.paragraph_format.left_indent = Inches(1)
    meta_p.paragraph_format.space_before = Pt(12)
    meta_p.paragraph_format.space_after = Pt(12)
    
    run_meta = meta_p.add_run("Document Version: ")
    run_meta.bold = True
    meta_p.add_run("1.0.0\n")
    
    run_meta = meta_p.add_run("Date: ")
    run_meta.bold = True
    meta_p.add_run("July 29, 2026\n")
    
    run_meta = meta_p.add_run("Subject: ")
    run_meta.bold = True
    meta_p.add_run("AI Guardrail Architecture, Objectives, Working Mechanism, and Code Integration\n")
    
    run_meta = meta_p.add_run("Target System: ")
    run_meta.bold = True
    meta_p.add_run("Streamlit AI Assistant & Document Analyzer Module\n")
    
    doc.add_page_break()
    
    # Heading 1: What is a Guardrail?
    h1 = doc.add_heading("1. What is an AI Guardrail?", level=1)
    h1.paragraph_format.space_before = Pt(18)
    h1.paragraph_format.space_after = Pt(6)
    
    p = doc.add_paragraph(
        "In artificial intelligence and large language model (LLM) systems, a guardrail is a safety and control layer "
        "positioned between the user interface and the model. Its main responsibility is to govern inputs (user queries, "
        "uploaded text) and outputs (model responses) to ensure that the system operates safely, ethically, and strictly "
        "within its designated operational boundaries."
    )
    p.paragraph_format.space_after = Pt(12)
    
    p = doc.add_paragraph(
        "Within the Construction Intelligence Hub, the AI Guardrail is implemented as an input-validation classifier. "
        "Because the application is specifically tailored for construction project teams, it is critical that the "
        "on-device LLM (powered by Ollama) is not exploited as a general-purpose chatbot. The guardrail intercepts "
        "every prompt and document chunk to ensure that only construction-relevant topics are processed, immediately "
        "blocking and warning the user if off-topic queries are detected."
    )
    p.paragraph_format.space_after = Pt(12)
    
    # Heading 2: Objectives
    h2 = doc.add_heading("2. Guardrail Objectives", level=1)
    h2.paragraph_format.space_before = Pt(18)
    h2.paragraph_format.space_after = Pt(6)
    
    doc.add_paragraph(
        "The implementation of the guardrail system in the Construction Intelligence Hub serves several key purposes:"
    )
    
    # Bullets
    bullets = [
        ("Domain Alignment", "Ensure the assistant remains dedicated to construction analytics, project management, scheduling, cost estimation, and material tracking. The assistant is not meant to write code, compose poetry, or answer general trivia."),
        ("Resource Optimization", "Running LLMs locally on workstation hardware (via Ollama) consumes significant CPU/GPU resources. Restricting queries to construction-specific tasks prevents the system from being bogged down by off-topic, non-work-related queries."),
        ("Data Safety and User Experience", "By providing structured feedback immediately when a query is blocked, users learn the limitations and intended scope of the tool, leading to higher efficiency and better expectations of AI-generated assistance."),
        ("Failsafe Resilience (Fail-Open Design)", "If the Ollama server is offline or unreachable, the guardrail system is designed to allow the query to pass through. This ensures that the primary application handles the reachability warning directly, preventing confusing or misleading 'guardrail block' errors.")
    ]
    
    for title, desc in bullets:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(4)
        run_title = bp.add_run(f"{title}: ")
        run_title.bold = True
        bp.add_run(desc)
        
    doc.add_paragraph("\n")
    
    # Heading 3: Working Mechanism
    h3 = doc.add_heading("3. Working Mechanism of the Guardrail", level=1)
    h3.paragraph_format.space_before = Pt(18)
    h3.paragraph_format.space_after = Pt(6)
    
    doc.add_paragraph(
        "The guardrail operates as a high-speed, low-overhead binary classifier powered by the same local LLM selected "
        "by the user. It is built as a deterministic filter (configured with a temperature of 0.0) that returns either "
        "an 'ALLOW' or 'BLOCK' classification."
    )
    
    # Step-by-Step explanation
    steps = [
        ("Step 1: Interception", "When a user submits a question in the chat interface or requests document analysis, the application intercepts the input before passing it to the main conversation history or analysis chain."),
        ("Step 2: Guardrail Query Preparation", "The query is packaged into a specific prompt format and sent to the Ollama local inference endpoint (/api/generate). The request includes a specialized system prompt defining the classification boundaries."),
        ("Step 3: Local LLM Classification", "The local model evaluates the prompt and determines whether it falls under construction topics or standard greetings. The classification prompt is optimized for a binary response: ALLOW or BLOCK."),
        ("Step 4: Response Sanitization", "The application receives the classification, strips whitespace, converts it to uppercase, and checks the status:"),
        ("  • ALLOW", "The query is approved, and the application proceeds to generate the actual response from the AI assistant."),
        ("  • BLOCK", "The query is rejected. The application stops the process and returns a standardized refusal message in a warning box."),
        ("  • CONNECTION FAILS", "If the Ollama server cannot be reached, the system fails open (allows the query), letting the primary UI display connection details and setup advice.")
    ]
    
    for label, text in steps:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.space_after = Pt(3)
        run_lbl = p.add_run(f"{label}: ")
        run_lbl.bold = True
        p.add_run(text)
        
    doc.add_heading("The Classifier System Prompt", level=2)
    doc.add_paragraph(
        "The underlying classifier relies on the following rigid instructions to make classification decisions:"
    )
    
    system_prompt_text = (
        "You are a strict guardrail classifier for a construction dashboard assistant.\n"
        "Your task is to classify whether the user's input query is related to construction, building, architecture,\n"
        "engineering, scheduling, materials, project management, estimation, safety, or related construction activities.\n"
        "You should also ALLOW standard short greetings (like 'hi', 'hello', 'hey', 'good morning') or queries asking\n"
        "who you are or what you can do.\n\n"
        "Reply with exactly 'ALLOW' if the query is construction-related or a standard greeting/general query.\n"
        "Reply with exactly 'BLOCK' if the query is completely unrelated to construction.\n"
        "Do not explain. Just output ALLOW or BLOCK."
    )
    add_code_block(doc, system_prompt_text)
    
    doc.add_page_break()
    
    # Heading 4: How it is Integrated
    h4 = doc.add_heading("4. Implementation and Integration Details", level=1)
    h4.paragraph_format.space_before = Pt(18)
    h4.paragraph_format.space_after = Pt(6)
    
    doc.add_paragraph(
        "The guardrail architecture is fully integrated into the codebase across three main directories: "
        "utilities (utils/), application modules (modules/), and unit testing (tests/)."
    )
    
    # Subheading: Utility Module
    doc.add_heading("4.1. Utility Module (utils/guardrails.py)", level=2)
    doc.add_paragraph(
        "The core logic lives in check_construction_guardrail(). This function runs the local LLM generation "
        "using a temperature of 0.0 to guarantee deterministic results. If a connection error occurs, the function "
        "recovers gracefully by failing open."
    )
    
    guardrail_code = (
        "def check_construction_guardrail(query: str, model: str) -> tuple[bool, str]:\n"
        "    system_prompt = (\n"
        "        \"You are a strict guardrail classifier...\"\n"
        "    )\n"
        "    response = generate(\n"
        "        prompt=f\"User Query: {query}\",\n"
        "        model=model,\n"
        "        system=system_prompt,\n"
        "        temperature=0.0\n"
        "    )\n"
        "    cleaned_response = response.strip().upper()\n"
        "    if \"⚠️\" in cleaned_response or \"COULD NOT REACH OLLAMA\" in cleaned_response:\n"
        "        return True, \"\"\n"
        "    if \"BLOCK\" in cleaned_response:\n"
        "        return False, (\n"
        "            \"⚠️ Guardrail Warning: I'm sorry, but I can only answer construction-related queries...\"\n"
        "        )\n"
        "    return True, \"\""
    )
    add_code_block(doc, guardrail_code)
    
    # Subheading: AI Assistant Module
    doc.add_heading("4.2. Streamlit UI Integration (modules/ai_assistant.py)", level=2)
    doc.add_paragraph(
        "In modules/ai_assistant.py, the guardrail check is integrated in two distinct entry points: "
        "the Chat Interface and the Document Analyzer. A checkbox enables/disables the validation rules."
    )
    
    ui_integration_code = (
        "# 1. UI Checkbox for User Control\n"
        "enable_guardrails = st.checkbox(\n"
        "    \"Enable Construction Guardrails\",\n"
        "    value=True,\n"
        "    help=\"Block off-topic queries and document processing using local AI guardrails.\"\n"
        ")\n\n"
        "# 2. Chat Query Guardrail Check\n"
        "if prompt := st.chat_input(\"Ask about estimates, materials...\"):\n"
        "    is_allowed = True\n"
        "    refusal_msg = \"\"\n"
        "    if enable_guardrails:\n"
        "        with st.spinner(\"Checking guardrails...\"):\n"
        "            is_allowed, refusal_msg = check_construction_guardrail(prompt, model=model)\n"
        "    \n"
        "    with st.chat_message(\"assistant\"):\n"
        "        if not is_allowed:\n"
        "            reply = refusal_msg\n"
        "            st.warning(reply)\n"
        "        else:\n"
        "            # Process allowed query\n"
        "            reply = chat(st.session_state.chat_history, model=model)\n\n"
        "# 3. Document Analysis Guardrail Check\n"
        "if st.button(\"Analyze Document\"):\n"
        "    is_allowed = True\n"
        "    if enable_guardrails:\n"
        "        with st.spinner(\"Checking document guardrails...\"):\n"
        "            # We run the guardrail check on the first 1000 characters of the document\n"
        "            is_allowed, refusal_msg = check_construction_guardrail(text[:1000], model=model)\n"
        "    if not is_allowed:\n"
        "        st.warning(refusal_msg)\n"
        "    else:\n"
        "        # Perform document analysis..."
    )
    add_code_block(doc, ui_integration_code)
    
    # Subheading: Test suite
    doc.add_heading("4.3. Unit Testing Integration (tests/test_guardrails.py)", level=2)
    doc.add_paragraph(
        "Comprehensive unit tests verify correct behavior across a range of inputs using python's "
        "unittest.mock.patch utility to simulate Ollama responses:"
    )
    
    test_code = (
        "@patch(\"utils.guardrails.generate\")\n"
        "def test_construction_query_allowed(mock_generate):\n"
        "    mock_generate.return_value = \"ALLOW\"\n"
        "    allowed, msg = check_construction_guardrail(\"What is the cost of concrete?\", model=\"llama3.1\")\n"
        "    assert allowed is True\n"
        "    assert msg == \"\"\n\n"
        "@patch(\"utils.guardrails.generate\")\n"
        "def test_off_topic_query_blocked(mock_generate):\n"
        "    mock_generate.return_value = \"BLOCK\"\n"
        "    allowed, msg = check_construction_guardrail(\"Write a python function to sort a list\", model=\"llama3.1\")\n"
        "    assert allowed is False\n"
        "    assert \"Guardrail Warning\" in msg\n\n"
        "@patch(\"utils.guardrails.generate\")\n"
        "def test_ollama_offline_failsafe(mock_generate):\n"
        "    mock_generate.return_value = \"⚠️ Could not reach Ollama (Connection error)\"\n"
        "    allowed, msg = check_construction_guardrail(\"Concrete estimation\", model=\"llama3.1\")\n"
        "    assert allowed is True\n"
        "    assert msg == \"\""
    )
    add_code_block(doc, test_code)
    
    # Save document
    filename = "Construction_Intelligence_Hub_Guardrails.docx"
    doc.save(filename)
    print(f"Document successfully created as {filename}")

if __name__ == "__main__":
    create_document()
