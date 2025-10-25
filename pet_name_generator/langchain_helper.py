from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain.agents import initialize_agent,AgentType
from dotenv import load_dotenv

load_dotenv()

def generate_pet_name(animal_type:str,pet_color:str):
    template="I have a pet {animal_type} and it is {pet_color} in color i want a cool name for it. Suggest 5 cool names for my pet."
    prompt=PromptTemplate(
        input_variables=["animal_type","pet_color"],
        template=template,
    ) 
    llm=ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.7,
    )
    name_chain=LLMChain(llm=llm,prompt=prompt,output_key="pet_names")
    response=name_chain.invoke({"animal_type":animal_type,"pet_color":pet_color})
    return response

def langchain_agent():
    llm=ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
    )
    tools=load_tools(["wikipedia","llm-math"],llm=llm)
    agent=initialize_agent(
                            tools,
                            llm,
                            agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
                           handle_parsing_errors=True,
                           verbose=True,
                        )
    result=agent.invoke({
        "input":"what is the average age of a dog? multiply that age by 3",
        "chat_history":[]
        })
    print(result["output"])

if __name__ == "__main__":
    # print(generate_pet_name("cheetah"))
    langchain_agent()