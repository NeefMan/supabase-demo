import streamlit as st
import os
from supabase import create_client, Client
import pandas as pd
from supabase_demo.dashboard.price_conversion import cents_to_dollars

def main():
    st.set_page_config(
        page_title="Supabase Demo",
        page_icon="😁",
        layout="wide"
    )

    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_KEY")
    if not url or not key:
        st.error("Set SUPABASE_URL and SUPABASE_KEY in the project .env file.")
        st.stop()

    supabase: Client = create_client(url, key)

    response = (
        supabase.table("menu_items")
        .select("name", "description", "price_cents", "is_available")
        .execute()
    )

    df = pd.DataFrame(response.data)

    df["price_cents"] = df["price_cents"].apply(cents_to_dollars)

    st.data_editor(
        df, 
        num_rows="dynamic", 
        width="content",
        column_config={
            "price_cents": st.column_config.NumberColumn(
                label="Price",
                format="$%.2f",
                min_value=0.0,
                step=0.01
            )
        }
    )


if __name__ == "__main__":
    main()