import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv  # <-- Add this import

# Load environment variables from your .env file
load_dotenv()
# 2. Create interactive text boxes in the sidebar/UI
city_input = st.text_input("Enter a city:", value="Paris")
size_input = st.selectbox("Explanation length:", ["short", "medium", "detailed"])
# 3. Create a trigger button
if st.button("Generate Our git Guide"):
    # 4. Use the inputs to generate the prompt and get the result
    model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    system_template = "You are a tour guide who explains everything {size} length"
    human_template = "Give me 5 popular tourist destinations in {city}"

    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_template),
        ("user", human_template)
    ])

    parser = StrOutputParser()
    chain = prompt_template | model | parser
    # Show a loading spinner while the API responds
    with st.spinner("Thinking..."):
        result = chain.invoke({"size": size_input, "city": city_input})
        # Display the result in the Streamlit app
        st.write(result)  # Print the entire result object to see its structure     

