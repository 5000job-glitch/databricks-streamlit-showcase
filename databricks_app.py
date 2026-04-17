from pathlib import Path

import streamlit as st


st.set_page_config(page_title="Databricks Project", layout="wide")


IMAGE_DIR = Path(__file__).resolve().parent / "images" / "datab"


def image_path(filename: str) -> Path:
    return IMAGE_DIR / filename


st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: none;
        padding-left: 5rem;
        padding-right: 2rem;
    }

    [data-testid="stAppViewContainer"] > .main {
        padding-left: 0;
    }

    [data-testid="stHorizontalBlock"] {
        gap: 0.75rem;
    }

    [data-testid="stSidebar"] {
        background: #eef2f7;
        border-right: 1px solid #d9e2ef;
    }

    [data-testid="stSidebar"] .stRadio label {
        color: #244a7d;
        font-weight: 500;
    }

    [data-testid="stSidebar"] h1 {
        color: #1f4c87;
    }

    .sidebar-logo {
        font-size: 4.2rem;
        text-align: left;
        line-height: 1;
        margin: 0.5rem 0 1.75rem;
        color: #1c78d1;
    }

    .page-subtitle {
        color: #2f4158;
        font-size: 1rem;
        margin-bottom: 1.15rem;
        max-width: 980px;
    }

    .section-card {
        background: #f6f8fc;
        border: 1px solid #d9e2ef;
        border-radius: 12px;
        padding: 0.9rem 1rem;
        margin-bottom: 1.1rem;
        max-width: 1040px;
    }

    .section-heading {
        color: #1f4c87;
        font-size: 1.05rem;
        font-weight: 700;
        margin: 0;
    }

    .section-text {
        color: #2f4158;
        margin: 0.5rem 0 0;
        line-height: 1.6;
    }

    .image-frame {
        margin-top: 0.35rem;
        margin-bottom: 0.5rem;
        max-width: 1040px;
    }

    .section-label {
        color: #1f4c87;
        font-size: 1.35rem;
        font-weight: 700;
        margin: 1rem 0 0.75rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def show_image(filename: str, caption: str, width: int = 7) -> None:
    columns = st.columns([width, max(12 - width, 1)])
    with columns[0]:
        st.markdown('<div class="image-frame">', unsafe_allow_html=True)
        st.image(image_path(filename), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.caption(caption)


def render_title(title: str, icon: str, subtitle: str) -> None:
    st.title(f"{icon} {title}")
    if subtitle:
        st.markdown(
            f'<div class="page-subtitle">{subtitle}</div>',
            unsafe_allow_html=True,
        )


def render_section_label(label: str) -> None:
    st.markdown(
        f'<div class="section-label">{label}</div>',
        unsafe_allow_html=True,
    )


def render_note(title: str, text: str) -> None:
    st.markdown(
        f"""
        <div class="section-card">
            <p class="section-heading">{title}</p>
            <p class="section-text">{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_intro() -> None:
    render_title(
        "Databricks Project",
        "📙",
        "A practical showcase of parameterized notebook workflows, Spark-based querying, SQL/PySpark transformation, and reusable data processing in Databricks.",
    )
    render_section_label("🧭 Project Overview")
    st.write("This project demonstrates:")
    st.markdown(
        """
        - **Parameterized notebook execution** using runtime inputs.
        - **Reusable runtime values** for reporting and processing windows.
        - **Reading and querying source data in Spark** for downstream transformation.
        - **SQL and PySpark transformation logic** within the same workflow.
        - **Temporary view creation** for reuse across notebook steps.
        - A practical **notebook-based data engineering workflow** in Databricks.
        """
    )

    render_section_label("⭐ Key Highlights")
    st.markdown(
        """
        - Widget-driven notebook parameterization
        - Dynamic processing based on report dates or runtime inputs
        - SQL and PySpark used together in one workflow
        - Source data retrieval and temporary view creation
        - Transformation logic for analytics-ready datasets
        - Practical use of Databricks as part of a larger data pipeline
        """
    )


def render_notebook_parameterization() -> None:
    render_title(
        "Parameterized Notebook Workflow",
        "🧩",
        "Runtime widget inputs are used to control reporting periods and reusable execution behavior.",
    )
    render_note(
        "Widget-Driven Execution",
        "The notebook is parameterized so report dates and processing periods can be passed dynamically instead of being hardcoded into the workflow.",
    )
    show_image(
        "image.png",
        "Parameterized notebook using runtime widget input to control reporting and processing periods.",
        width=8,
    )


def render_source_query_logic() -> None:
    render_title(
        "Source Retrieval And Spark Querying",
        "🔎",
        "Source extraction and Spark query logic are combined with temporary view creation for downstream reuse.",
    )
    render_note(
        "Spark Read Pattern",
        "This step shows how source data is retrieved, queried, and registered as a temporary view so later notebook cells can reuse a consistent in-memory structure.",
    )
    show_image(
        "image (3).png",
        "Notebook step showing source retrieval, query logic, Spark read pattern, and temporary view creation.",
        width=9,
    )


def render_transformation_logic() -> None:
    render_title(
        "SQL And PySpark Transformation",
        "⚙️",
        "Transformation logic uses Databricks SQL and PySpark together to shape analysis-ready data.",
    )
    render_note(
        "Transformation Logic",
        "The workflow combines SQL-style transformation steps with Spark-based processing to prepare reusable datasets for downstream analytics.",
    )
    show_image(
        "image (2).png",
        "SQL-based transformation logic used to shape and prepare analysis-ready data.",
        width=8,
    )


def render_supporting_details() -> None:
    render_title(
        "Additional Implementation Details",
        "📎",
        "Supporting notebook evidence that reinforces the practical Databricks workflow.",
    )
    st.write(
        "These screenshots highlight the reusable notebook patterns behind the Databricks implementation."
    )

    columns = st.columns([1, 1], gap="large")
    with columns[0]:
        st.markdown('<div class="image-frame">', unsafe_allow_html=True)
        st.image(image_path("image (1).png"), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.caption("Utility notebook example for schema and column discovery across tables.")


def render_takeaway() -> None:
    render_title(
        "Final Takeaway",
        "✅",
        "",
    )
    render_note(
        "Closing Summary",
        "This project reflects how I use Databricks in practice: parameterizing notebooks for reuse, querying and shaping source data with Spark, combining SQL and PySpark where appropriate, and preparing datasets for downstream analytics.",
    )


sections = {
    "Introduction": render_intro,
    "Notebook Workflow": render_notebook_parameterization,
    "Source Querying": render_source_query_logic,
    "Transformation Logic": render_transformation_logic,
    "Supporting Details": render_supporting_details,
    "Final Takeaway": render_takeaway,
}


with st.sidebar:
    st.markdown('<div class="sidebar-logo">🧱💻</div>', unsafe_allow_html=True)
    st.title("Project Sections")
    selected_section = st.radio(
        "Navigate the showcase",
        list(sections.keys()),
        label_visibility="collapsed",
    )


sections[selected_section]()
