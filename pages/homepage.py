from pathlib import Path
import time

import streamlit as st

from services.json_service import find_account

CAROUSEL_DIR = Path("static/images/carousel")
IMAGES = sorted(CAROUSEL_DIR.glob("*.jpg"))
SLIDE_SECONDS = 5  # seconds per slide


def change_slide(step):
    # Go to the next or previous slide
    st.session_state.carousel_index = (
        st.session_state.carousel_index + step
    ) % len(IMAGES)
    # Restart the timer
    st.session_state.carousel_last_change = time.time()


# Reruns only the carousel every few seconds
@st.fragment(run_every=SLIDE_SECONDS)
def show_carousel():
    if not IMAGES:
        return

    # First time setup
    if "carousel_index" not in st.session_state:
        st.session_state.carousel_index = 0
        st.session_state.carousel_last_change = time.time()

    # Go to the next slide when time is up
    time_passed = time.time() - st.session_state.carousel_last_change
    if time_passed >= SLIDE_SECONDS - 0.5:
        change_slide(1)

    index = st.session_state.carousel_index

    # Add all slides, CSS hides the hidden ones
    with st.container(key="carousel"):
        for i in range(len(IMAGES)):
            with st.container(key=f"slide_{i}"):
                st.image(str(IMAGES[i]), width="stretch")

    # Show only the current slide
    st.markdown(
        f"<style>.st-key-slide_{index} {{ opacity: 1; }}</style>",
        unsafe_allow_html=True,
    )

    # Previous button, dots, next button
    with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center"):
        st.button("◀", key="prev", on_click=change_slide, args=(-1,))

        dots = ""
        for i in range(len(IMAGES)):
            if i == index:
                dots += "● "
            else:
                dots += "○ "
        st.write(dots)

        st.button("▶", key="next", on_click=change_slide, args=(1,))

def show_home():
    show_carousel()

    # Browse tickets box
    with st.container(border=True):
        col1, col2 = st.columns(2, vertical_alignment="center")

        with col1:
            st.subheader("Want to explore the park?")
            st.write("Go there now!")

        with col2:
            if st.button("Browse Tickets", width="stretch"):
                st.switch_page(st.session_state.pages["browse_tickets"])

    # Order history box
    with st.container(border=True):
        st.subheader("Already bought tickets? View your orders!")

        user = find_account(st.session_state.current_account)

        if user is None or not user["tickets"]:
            st.write("You have no ticket orders yet.")
        else:
            for i, ticket in enumerate(user["tickets"]):
                with st.container(border=True):
                    st.write(f"**{ticket['type']}**")
                    st.write(f"Time of Order: {ticket['time_of_order']}")
                    st.write(f"Date of Planned Visit: {ticket['date_of_visit']}")

                    if st.button("See More", key=f"see_more_{i}"):
                        st.session_state.selected_ticket = i
                        st.switch_page(st.session_state.pages["display_orders"])



