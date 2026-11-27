import streamlit as st

from services.json_service import find_account


def show_display_orders():
    # Shows one order's details
    current_user = find_account(st.session_state.current_account)

    # Get the user's orders
    tickets = []
    if current_user is not None:
        tickets = current_user.get("tickets", [])

    # Get the order picked on the home page
    selected_ticket = st.session_state.get("selected_ticket")

    if selected_ticket is None or not (0 <= selected_ticket < len(tickets)):
        st.info("No order selected. Choose an order from the home page.")
        if st.button("Back to home"):
            st.switch_page(st.session_state.pages["home"])
        return

    ticket = tickets[selected_ticket]

    # Display ticket details
    st.subheader(ticket["type"])
    st.write(f"Date of Visit: {ticket['date_of_visit']}")
    st.write(f"Time of Order: {ticket['time_of_order']}")

    st.divider()

    # Display ticket amounts and price
    st.write(f"Adults: {ticket['adults']}")
    st.write(f"Children: {ticket['children']}")
    st.write(f"Total Price: ${ticket['total_price']:.2f}")

    st.divider()

    if st.button("Back to home"):
        st.switch_page(st.session_state.pages["home"])
