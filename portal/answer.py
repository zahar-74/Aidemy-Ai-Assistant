import json
import os
import time
from langchain_google_vertexai import VertexAI
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage

def answer_thinking(question, options, user_response, answer, region):
    try:
        llm = VertexAI(model_name="gemini-2.5-flash", location=region)
        
        input_msg = HumanMessage(content=[f"Here is the question: {question}, here are the available options: {options}, this student's answer: {user_response}, whereas the correct answer is: {answer}"])
        prompt_template = ChatPromptTemplate.from_messages(
            [
                SystemMessage(
                    content=(
                        "You are a helpful teacher trying to teach the student the question. You were given the question and a set of multiple choices. "
                        "Explain what the correct answer is and why the student's answer was right or wrong. Use a friendly and encouraging tone."
                    )
                ),
                input_msg,
            ]
        )
        
        prompt = prompt_template.format()
        response = llm.invoke(prompt)
        print(f"response: {response}")
        
        return response
    except Exception as e:
        print(f"Error sending message to chatbot: {e}")
        return f"Unable to process your request at this time. Due to the following reason: {str(e)}"
