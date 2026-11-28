import streamlit as st

from services.json_service import load_ticket_types


def show_browse_tickets():
    # Shows every ticket type

    if st.button("Back to home"):
        st.switch_page(st.session_state.pages["home"])

    # Page title
    st.markdown(
        """
        <div class="title">
            <h1>Embark on your journey today!</h1>
            <p>Order your tickets now!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Load ticket types
    ticket_types = load_ticket_types()

    # Display tickets in rows of two
    for i in range(0, len(ticket_types), 2):

        cols = st.columns(2, gap="medium")

        for j, col in enumerate(cols):

            index = i + j

            if index >= len(ticket_types):
                break

            ticket = ticket_types[index]

            with col:
                # Make cards in a row the same height
                with st.container(border=True, height="stretch"):

                    st.image(
                        f"static/images/{ticket['image']}",
                        width="stretch"
                    )

                    st.subheader(ticket["name"])

<<<<<<< HEAD
                    st.markdown(
                    f'<p class="ticket-desc">{ticket["description"]}</p>',
                    unsafe_allow_html=True,
                    )
=======
                    st.write(ticket["description"])
                    st.write(f"Adult Price: ${ticket['adult_price']:.2f}")
                    st.write(f"Child Price: ${ticket['child_price']:.2f}")

                    # Push the button to the bottom
                    st.space("stretch")

>>>>>>> c50571d08764d911132fc04e244aa61535fdcfdb
                    if st.button(
                        "Order Now",
                        key=f"order_{ticket['id']}",
                        width="stretch"
                    ):
                        st.session_state.current_ticket_order = ticket["id"]
                        st.switch_page(
                            st.session_state.pages["order_tickets"]
                        )

