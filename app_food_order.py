# app_food_order.py

import streamlit as st

def main():
    st.set_page_config(
        page_title="Food Ordering System",
        page_icon=":fork_and_knife:",
        layout="centered"
    )
    
    st.title("Food Ordering System")
    st.markdown("---")
    
    if 'order_history' not in st.session_state:
        st.session_state.order_history = []
    
    st.subheader("Order Details")
    
    customer_name = st.text_input(
        "Customer Name",
        placeholder="Enter your full name"
    )
    
    food_menu = {
        "Nasi Lemak": 5,
        "Chicken Chop": 12,
        "Burger": 8
    }
    
    food_selection = st.selectbox(
        "Select Food",
        options=list(food_menu.keys())
    )
    
    quantity = st.number_input(
        "Quantity",
        min_value=0,
        step=1,
        value=1
    )
    
    selected_price = food_menu[food_selection]
    st.info(f"Price per item: RM{selected_price}")
    
    st.markdown("---")
    
    if st.button("Order", type="primary", use_container_width=True):
        try:
            if not customer_name or customer_name.strip() == "":
                raise ValueError("Customer name cannot be empty. Please enter your name.")
            
            if quantity <= 0:
                raise ValueError("Quantity must be greater than 0.")
            
            total_price = selected_price * quantity
            
            order_info = {
                "customer_name": customer_name.strip(),
                "food_selection": food_selection,
                "quantity": quantity,
                "price_per_item": selected_price,
                "total_price": total_price
            }
            
            st.session_state.order_history.append(order_info)
            
            st.success("Order placed successfully!")
            
            st.markdown("### Order Confirmation")
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("Customer Details:")
                st.write(f"Name: {order_info['customer_name']}")
                
            with col2:
                st.markdown("Order Details:")
                st.write(f"Food: {order_info['food_selection']}")
                st.write(f"Quantity: {order_info['quantity']}")
            
            st.markdown("Payment Information:")
            st.write(f"Price per item: RM{order_info['price_per_item']}")
            st.write(f"Total Price: RM{order_info['total_price']}")
            
            st.markdown("Thank you for your order!")
            
        except ValueError as ve:
            st.error(str(ve))
            st.warning("Please fix the errors above and try again.")
            
        except Exception as e:
            st.error(f"An unexpected error occurred: {str(e)}")
            st.warning("Please try again or contact support if the issue persists.")
    
    with st.sidebar:
        st.header("Order Summary")
        st.markdown("---")
        
        if st.session_state.order_history:
            st.write(f"Total Orders: {len(st.session_state.order_history)}")
            
            st.subheader("Recent Orders:")
            for i, order in enumerate(reversed(st.session_state.order_history[-5:]), 1):
                with st.expander(f"Order #{len(st.session_state.order_history) - i + 1}"):
                    st.write(f"Customer: {order['customer_name']}")
                    st.write(f"Food: {order['food_selection']}")
                    st.write(f"Quantity: {order['quantity']}")
                    st.write(f"Total: RM{order['total_price']}")
            
            if st.button("Clear History", type="secondary"):
                st.session_state.order_history.clear()
                st.rerun()
        else:
            st.info("No orders placed yet")
        
        st.markdown("---")
        st.markdown("Menu:")
        st.markdown("""
        - Nasi Lemak - RM5
        - Chicken Chop - RM12
        - Burger - RM8
        """)

if __name__ == "__main__":
    main()