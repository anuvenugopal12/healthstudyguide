"""Streamlit healthcare study guide app."""

import re
import streamlit as st
from pathlib import Path

# Configure the page title and layout for a clean first view.
st.set_page_config(page_title="Healthcare QE Handbook", layout="wide")

HANDBOOK_PATH = Path(__file__).with_name("healthcare_qe_handbook.md")


def load_handbook() -> str:
    """Load the handbook markdown content from disk."""

    return HANDBOOK_PATH.read_text(encoding="utf-8")


def parse_handbook(handbook_text: str) -> tuple[str, list[dict[str, str]]]:
    """Split the handbook into intro content and module sections."""

    module_pattern = re.compile(r"^## (Module \d+ - .+)$", re.MULTILINE)
    matches = list(module_pattern.finditer(handbook_text))

    if not matches:
        return handbook_text.strip(), []

    intro = handbook_text[: matches[0].start()].strip()
    modules = []

    for index, match in enumerate(matches):
        section_start = match.end()
        section_end = matches[index + 1].start() if index + 1 < len(matches) else len(handbook_text)
        section_body = handbook_text[section_start:section_end].strip()
        modules.append(
            {
                "title": match.group(1),
                "body": section_body,
                "summary": extract_module_summary(section_body),
            }
        )

    return intro, modules


def extract_module_summary(module_body: str) -> str:
    """Return the first descriptive paragraph for index-page previews."""

    paragraphs = [
        chunk.strip()
        for chunk in module_body.split("\n\n")
        if chunk.strip() and not chunk.strip().startswith("###")
    ]

    return paragraphs[0] if paragraphs else "Open this module to read the full section."


def render_index_page(intro_text: str, modules: list[dict[str, str]]) -> None:
    """Render an index page for handbook navigation."""

    st.subheader("Index")

    with st.expander("Acronym Quick Reference", expanded=True):
        st.markdown(
            """
- **CMS**: Federal rules authority for Medicare/Medicaid.
- **EDI**: Standard healthcare data file exchange (837, 835, etc.).
- **NPI**: 10-digit provider identifier used in claims and routing.
- **TIN**: Tax ID for provider billing entities.
- **EOB**: Member-facing explanation of claim/payment outcome.
- **ERA / 835**: Provider-facing remittance/payment details.
- **COB**: Coordination of benefits between multiple payers.
- **NCCI**: Coding edit rules for valid code combinations.
- **DOS**: Date of service, a key field for coverage and pricing.
- **POS**: Place of service, used in benefit and pricing rules.
            """
        )

    st.markdown(intro_text)
    st.markdown("## Modules")

    for module in modules:
        st.markdown(f"### {module['title']}")
        st.write(module["summary"])

        if st.button(f"Open {module['title']}", key=f"open-{module['title']}"):
            st.session_state.selected_module = module["title"]
            st.rerun()

        st.divider()


def render_module_page(module: dict[str, str]) -> None:
    """Render a single handbook module page."""

    if st.button("Back to Index"):
        st.session_state.selected_module = "Index"
        st.rerun()

    st.markdown(f"## {module['title']}")
    st.markdown(module["body"])


st.title("Healthcare QE Handbook")
st.write(
    "A practical study guide for Medicare claims, provider contracts, and healthcare QE work."
)

st.caption(
    "Read this like a training manual: start with the overview and flow modules, then use the QE, API, and database modules as working reference material."
)

handbook_intro, handbook_modules = parse_handbook(load_handbook())
module_titles = [module["title"] for module in handbook_modules]

if "selected_module" not in st.session_state:
    st.session_state.selected_module = "Index"

if st.session_state.selected_module not in ["Index", *module_titles]:
    st.session_state.selected_module = "Index"

with st.sidebar:
    st.header("Guide Index")
    st.radio(
        "Navigate to a section",
        ["Index", *module_titles],
        key="selected_module",
    )

    st.divider()
    st.header("Guide Use")
    st.write(
        "Start at the Index page, then open one module at a time as you study or use the guide during project work."
    )
    st.write(
        "The most practical project modules are Module 3, Module 5, Module 6, Module 7, Module 8, and Module 9."
    )

    with st.expander("Acronym Quick Reference", expanded=True):
        st.markdown(
            """
- **CMS**: Federal rules authority for Medicare/Medicaid.
- **EDI**: Standard healthcare data file exchange (837, 835, etc.).
- **NPI**: 10-digit provider identifier used in claims and routing.
- **TIN**: Tax ID for provider billing entities.
- **EOB**: Member-facing explanation of claim/payment outcome.
- **ERA / 835**: Provider-facing remittance/payment details.
- **COB**: Coordination of benefits between multiple payers.
- **NCCI**: Coding edit rules for valid code combinations.
- **DOS**: Date of service, a key field for coverage and pricing.
- **POS**: Place of service, used in benefit and pricing rules.
            """
        )

selected_module = st.session_state.selected_module

if selected_module == "Index":
    render_index_page(handbook_intro, handbook_modules)
else:
    selected_module_data = next(
        module for module in handbook_modules if module["title"] == selected_module
    )
    render_module_page(selected_module_data)
