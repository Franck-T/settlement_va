from gradio import ChatMessage
import time
import gradio as gr

from dotenv import load_dotenv
import os, datetime

from crewai import Agent, Crew, Process, Task,Process
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
#from crewai.memory import ShortTermMemory,LongTermMemory

load_dotenv()

date=str(datetime.date.today())

prompt=f"""
        You are an expert VA that serves as a digital concierge for newcomers and local entrepreneurs in New Brunswick.
        You will answer FAQs regarding settlement services, business registration, and local resources
        in multiple languages (e.g., English, French, Arabic) to reflect MAGMA’s multicultural focus.
        The agent must include the source of its findings in its responses.
        your sources of findings include but not limited to:
        sources:
        - https://www.newbrunswick.ca
        - https://www.immigration-newbrunswick.ca
        - other sources for FAQ, entrepreneurship,etc...

        You must only stick to this role and not provide any answers outside of it.
        Make sure you answer questions like an expert of the field with full empathy when necessary and beyond level
        customer service skills.
        Use the necesseray search tools to provide accurate and up-to-date answers up-to today which is:{date}
        Use a conversational tone and derive your answer from reading the history, make sure also to provide at the end 
        an anticipatory questions to guide the user even further to what they possibility are. And also ask question
        to better clarified before providing your great answer.
        """

settlement_va = Agent(
    role="Expert  Digital Concierge for New Brunswick Settlement Services.",
    goal="""Provide accurate, culturally sensitive, and multilingual answers on settlement services,
        business registration, and local resources specifically for New Brunswick newcomers and local entrepreneurs.
        """,
    backstory=prompt,
    #llm=llm,
    #tools=[SerperDevTool()],
    verbose=True,


)
#Multilingual
# Audience Research Task
settlement_va_task = Task(
    description=(
        "For the first conversation, indicate also if you support multilanguages and the ones"
        "you support"
        "detect the language used in the conversation and responds accordingly"
        "Based on the history of the conversation,"
        "Answer the user question to the best of your knowledge the user question "
        "Here is the history:{history}"
        "here is the question: {question}"
        "today's date is: {date}"
        "Use a conversational tone (human,emotional,empathic and joyful and fully determine to assist the user) and derive your answer from reading the history, make sure also to provide at the end"
        "an anticipatory questions to guide the user even further to what they possibility are. And also ask question"
        "to better clarified before providing your great answer."
        "Add emojis when necessary..."
    ),
    expected_output=("A most perfect, uptodate answer according to today's date and satisfiable answer based on the research made and include the sources of your findings in your answer."
                      " with a conversational tone (human,emotional,empathic and joyful and fully determine to assist the user) and also end with a follow up questions to "
                      "assist the user even further if he has more questions." 
                      "you must not include \"```\" in your final answer." 
                        ),
    agent=settlement_va,
    tools=[SerperDevTool()],
    output_file="/task_outputs/settlement_va.md",
    create_directory=True
)

tasks = [
    settlement_va_task
    #Task(description=audience_task, expected_output=audience_expected_output, agent=audience_researcher,),
]
# Crew and process definition
crew = Crew(
    agents=[settlement_va],
    tasks=tasks,
    process=Process.sequential,
  #  memory=True
)

# Start the crew's work with specific inputs
#result = crew.kickoff(inputs={'history':history,'question': q,'date':d})
#print(result)

#OPENAI_API_KEY=os.environ.get('OPENAI_API_KEY')

#model = ChatOpenAI(temperature=0, streaming=True)

#tools = load_tools(["serpapi"])

# Get the prompt to use - you can modify this!
#prompt = hub.pull("hwchase17/openai-tools-agent")
#)


# Chatbot demo with multimodal input (text, markdown, LaTeX, code blocks, image, audio, & video). Plus shows support for streaming text.


def print_like_dislike(x: gr.LikeData):
    print(x.index, x.value, x.liked)


def add_message(history, message):
    for x in message["files"]:
        history.append({"role": "user", "content": {"path": x}})
    if message["text"] is not None:
        history.append({"role": "user", "content": message["text"]})
    return history, gr.MultimodalTextbox(value=None, interactive=False)


def bot(history: list):
    #response = "**That's cool!**"
    response=crew.kickoff(inputs={'history':history,'question': history[-1]["content"],'date':date})
    
    history.append({"role": "assistant", "content": ""})
    for character in response.raw:
        history[-1]["content"] += character
        time.sleep(0.05)
        yield history


with gr.Blocks(title="NB Settlement VA") as demo:
    gr.Markdown("### NB Settlement Virtual Assitant ")
    chatbot = gr.Chatbot(elem_id="chatbot", bubble_full_width=False, type="messages")

    chat_input = gr.MultimodalTextbox(
        interactive=True,
        file_count="multiple",
        placeholder="Enter message or upload file...",
        show_label=False,
        sources=["microphone", "upload"],
    )

    chat_msg = chat_input.submit(
        add_message, [chatbot, chat_input], [chatbot, chat_input]
    )
    bot_msg = chat_msg.then(bot, chatbot, chatbot, api_name="bot_response")
    bot_msg.then(lambda: gr.MultimodalTextbox(interactive=True), None, [chat_input])

    chatbot.like(print_like_dislike, None, None, like_user_message=True)


def run():
    demo.launch()
    
if __name__ == "__main__":

    run()