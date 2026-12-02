"""Single-player Streamlit word comparison game."""

from __future__ import annotations

import streamlit as st

from src.embeddings import EmbeddingService


@st.cache_resource
def get_embedding_service() -> EmbeddingService:
    """Share the loaded model across Streamlit reruns and user sessions."""
    return EmbeddingService()


def initialize_game_state() -> None:
    defaults = {"target": "", "guesses": [], "guess_error": "", "input_epoch": 0}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def choose_target() -> None:
    target = st.session_state[f"target_input_{st.session_state.input_epoch}"].strip()
    if not target:
        st.session_state.target_error = "Enter a target word."
        return
    st.session_state.target = target
    st.session_state.guesses = []
    st.session_state.guess_error = ""
    st.session_state.target_error = ""


def add_guess() -> None:
    guess = st.session_state[f"guess_input_{st.session_state.input_epoch}"].strip()
    if not guess:
        st.session_state.guess_error = "Enter a word to score."
        return
    if len(guess.split()) != 1:
        st.session_state.guess_error = "Please enter one word at a time."
        return

    try:
        score = get_embedding_service().rank_words(st.session_state.target, [guess])[0][1]
    except (OSError, RuntimeError, ValueError) as error:
        st.session_state.guess_error = f"Could not score that word: {error}"
        return

    st.session_state.guesses.append({"word": guess, "score": score})
    st.session_state.guess_error = ""


def reset_game() -> None:
    st.session_state.target = ""
    st.session_state.guesses = []
    st.session_state.guess_error = ""
    st.session_state.target_error = ""
    st.session_state.input_epoch += 1


def score_color(score: int) -> str:
    if score < 500:
        return "#d8f3dc"
    if score <= 700:
        return "#fff3bf"
    return "#ffe0e0"


initialize_game_state()
st.title("Experimental Contexto word game")
st.write("Choose a target word, then add words to see how closely they relate. Lower scores are closer.")

if not st.session_state.target:
    with st.form("target_form"):
        st.text_input("Target word", key=f"target_input_{st.session_state.input_epoch}")
        choose = st.form_submit_button("Choose", type="primary")
    if choose:
        choose_target()
        st.rerun()
    if st.session_state.get("target_error"):
        st.error(st.session_state.target_error)
else:
    st.markdown(
        f'<div style="background:#eef2ff; color:#1e3a8a; padding:0.8rem 1rem; '
        f'margin:0.5rem 0 1rem; border-radius:0.5rem; border-left:4px solid #6366f1;">'
        f'<strong>Target word:</strong> {st.session_state.target}</div>',
        unsafe_allow_html=True,
    )
    with st.form("guess_form", clear_on_submit=True):
        st.text_input("Add a word", key=f"guess_input_{st.session_state.input_epoch}")
        add = st.form_submit_button("Add word", type="primary")
    if add:
        add_guess()
        st.rerun()
    if st.session_state.guess_error:
        st.error(st.session_state.guess_error)

    for attempt in st.session_state.guesses:
        color = score_color(attempt["score"])
        st.markdown(
            f'<div style="background:{color}; color:#1f2937; padding:0.75rem 1rem; '
            f'margin:0.35rem 0; border-radius:0.5rem;">'
            f'<strong>{attempt["word"]}</strong> '
            f'<span>({attempt["score"]})</span></div>',
            unsafe_allow_html=True,
        )

    if st.button("Reset", type="secondary"):
        reset_game()
        st.rerun()
