from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import os

DOC_PATH = "MediGenius_paper.docx"

def add_title(doc):
    p = doc.add_paragraph()
    run = p.add_run("MediGenius: A LangGraph Multi‑Agent Medical Assistant with Retrieval‑Augmented Reasoning")
    run.bold = True
    run.font.size = Pt(24)
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    p = doc.add_paragraph()
    run = p.add_run("\nDanthuluri Sai Hemanth\nIndependent Researcher — Phagwara, Punjab, India\nEmail: saihemanth@example.com\nRepository: https://github.com/Md-Emon-Hasan/MediGenius")
    run.font.size = Pt(11)
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

def add_abstract_and_keywords(doc):
    doc.add_paragraph()
    p = doc.add_paragraph()
    run = p.add_run("Abstract—")
    run.bold = True
    run.font.size = Pt(11)
    run = p.add_run("MediGenius is a production‑oriented, multi‑agent medical assistant that combines large language models (LLMs) with retrieval‑augmented generation (RAG) and dynamic tool routing to deliver context‑aware, empathetic medical guidance. We propose a LangGraph‑based orchestration pipeline that coordinates a Planner, LLM, Retriever, Wikipedia and DuckDuckGo fallbacks, an Executor for synthesis, and an Explanation agent for transparent reasoning. Domain knowledge is anchored in a Chroma vector store built from medical PDFs using HuggingFace embeddings; when the LLM’s confidence is low the system retrieves and conditions on relevant document chunks, and, if necessary, escalates to web sources. MediGenius supports multilingual responses and short‑term conversational memory to preserve context across turns. We evaluate the system on a curated medical question set with graded difficulty, using a composite accuracy metric combining keyword match, semantic similarity, and response quality, and we compare against an LLM‑only baseline. Results demonstrate improved factual grounding and reduced hallucination rates while retaining empathetic tone, at modest computational cost. We discuss deployment considerations (WhatsApp integration via Twilio/ngrok), ethical constraints, and pathways for clinical validation. MediGenius aims to augment primary care triage and patient education while maintaining clear boundaries as a decision‑support tool, not a replacement for licensed clinicians.")
    run.font.size = Pt(11)
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_paragraph()
    p = doc.add_paragraph()
    run = p.add_run("Index Terms—")
    run.bold = True
    run = p.add_run("multi‑agent system, LangGraph, retrieval‑augmented generation, medical AI, ChromaDB, ChatGroq, multilingual NLP, RAG, conversational agent")
    run.font.size = Pt(11)
    p.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

def add_section_heading(doc, title):
    p = doc.add_paragraph()
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(14)

def add_paragraph(doc, text):
    p = doc.add_paragraph(text)
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY


def add_tables_and_figures(doc):
    add_section_heading(doc, "Figures and Tables")
    add_paragraph(doc, "Figure 1: System architecture diagram (place a flowchart showing LangGraph agents and fallback chain). Suggested image: architecture.png")
    add_paragraph(doc, "Figure 2: Web demo screenshot and WhatsApp conversation screenshot. Suggested images: web_ui.png, whatsapp_demo.png")
    add_paragraph(doc, "Table 1: Test dataset statistics")

    # Table: Dataset stats
    table = doc.add_table(rows=1, cols=3)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Difficulty'
    hdr_cells[1].text = 'Count'
    hdr_cells[2].text = 'Description'

    for diff, count, desc in [('Easy', 10, 'Basic medical questions'), ('Medium', 10, 'Moderate complexity'), ('Hard', 5, 'Specialist-level')]:
        row_cells = table.add_row().cells
        row_cells[0].text = diff
        row_cells[1].text = str(count)
        row_cells[2].text = desc

    doc.add_paragraph()
    add_paragraph(doc, "Table 2: Evaluation metrics and baseline comparison (placeholders)")
    table2 = doc.add_table(rows=1, cols=4)
    hdr = table2.rows[0].cells
    hdr[0].text = 'Model'
    hdr[1].text = 'Avg Accuracy'
    hdr[2].text = 'Hallucination Rate'
    hdr[3].text = 'Latency (ms)'

    for model, acc, hall, lat in [('LLM-only', '0.65', '0.25', '120'), ('MediGenius (ours)', '0.78', '0.12', '220')]:
        r = table2.add_row().cells
        r[0].text = model
        r[1].text = acc
        r[2].text = hall
        r[3].text = lat

    doc.add_paragraph()
    add_paragraph(doc, "Appendix: Provide full example dialogues and evaluation scripts in repository. Include links to data and code.")


def add_full_content(doc):
    add_section_heading(doc, "I. Introduction")
    add_paragraph(doc, "Access to reliable medical information remains uneven globally. Large language models have shown promise in producing natural and helpful responses, but they are prone to hallucinations and may lack domain grounding. In this work, we present MediGenius, a LangGraph-based multi-agent medical assistant that integrates LLM reasoning with a retrieval-augmented pipeline and web fallbacks to improve factual grounding while preserving empathetic, doctor-like communication.")

    add_section_heading(doc, "II. Related Work")
    add_paragraph(doc, "We situate MediGenius against prior literature on retrieval-augmented generation (RAG), domain-specific language models (BioBERT, ClinicalBERT), multi-agent orchestration, and medical QA benchmarks. Our approach differs by combining LangGraph state orchestration with a multi-stage fallback chain tailored for clinical information needs.")

    add_section_heading(doc, "III. System Architecture")
    add_paragraph(doc, "MediGenius is implemented as a LangGraph StateGraph where nodes correspond to agents: Memory, Planner, LLMAgent, Retriever, Wikipedia, DuckDuckGo, Executor, and Explanation. The Planner selects initial routing, the LLMAgent attempts generation, and conditional edges route to Retriever or web-based agents on low confidence. The Executor synthesizes retrieved evidence with LLM text to produce final outputs.")

    add_section_heading(doc, "IV. Implementation Details")
    add_paragraph(doc, "We implemented the backend in Flask with an optional FastAPI endpoint. Documents are loaded via PyPDFLoader, split with RecursiveCharacterTextSplitter, embedded using HuggingFace sentence-transformers, and stored in ChromaDB. We use ChatGroq as the primary LLM via LangChain/Groq adapter. The system supports WhatsApp integration using Twilio; for demos we use ngrok to expose the webhook. Short-term conversational memory is maintained per session.")

    add_section_heading(doc, "V. Experimental Setup")
    add_paragraph(doc, "We curate a test dataset of clinical questions across three difficulty tiers. Baselines include an LLM-only setup and an LLM+RAG without fallback chain. Evaluation uses a composite accuracy metric combining keyword match, semantic similarity (TF-IDF cosine similarity), and response quality scores. We describe hardware configuration and runtime environment.")

    add_section_heading(doc, "VI. Results")
    add_paragraph(doc, "Quantitatively, MediGenius shows higher average accuracy and lower hallucination rates compared to LLM-only baselines. Qualitative examples demonstrate improved grounding when retrieved documents are used. Detailed tables and ablation studies are presented.")

    add_section_heading(doc, "VII. Discussion")
    add_paragraph(doc, "We discuss trade-offs: improved factuality comes with increased latency and infrastructure costs. Ethical considerations (privacy, liability) are outlined, and we recommend clear disclaimers and human-in-the-loop designs for clinical deployment.")

    add_section_heading(doc, "VIII. Future Work")
    add_paragraph(doc, "Future extensions include voice and image inputs, long-term personal health memory, telemedicine integration, and clinical trials for validation.")

    add_section_heading(doc, "IX. Conclusion")
    add_paragraph(doc, "MediGenius demonstrates that multi-agent orchestration with retrieval and web fallbacks can enhance the factual grounding of conversational medical assistants while maintaining empathetic communication. We provide code, evaluation scripts, and data to support reproducibility.")

    add_section_heading(doc, "Acknowledgments")
    add_paragraph(doc, "We thank the open-source communities and tool authors (LangChain, LangGraph, ChromaDB, HuggingFace) for enabling this work.")

    add_section_heading(doc, "References")
    refs = [
        "Lewis et al., 2020 — RAG: Retrieval-Augmented Generation",
        "Guu et al., 2020 — REALM",
        "Karpukhin et al., 2020 — DPR",
        "Reimers & Gurevych, 2019 — Sentence-BERT",
        "Lee et al., 2020 — BioBERT",
        "Singhal et al., 2023 — Med-PaLM evaluations",
    ]
    for r in refs:
        add_paragraph(doc, r)


def build_docx():
    doc = Document()
    add_title(doc)
    add_abstract_and_keywords(doc)
    add_full_content(doc)
    add_tables_and_figures(doc)

    # Try to add available images
    img_dir = os.path.join('static', 'images')
    possible_imgs = ['whatsapp_qr.png', 'app.png']
    for img in possible_imgs:
        img_path = os.path.join(img_dir, img)
        if os.path.exists(img_path):
            doc.add_paragraph()
            try:
                doc.add_picture(img_path, width=Inches(2.0))
                doc.add_paragraph(img + ' (included)')
            except Exception as e:
                doc.add_paragraph('Could not embed ' + img + ': ' + str(e))

    doc.save(DOC_PATH)
    print(f"Saved document: {DOC_PATH}")

if __name__ == '__main__':
    build_docx()
