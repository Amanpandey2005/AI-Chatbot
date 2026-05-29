from langchain_community.llms import Ollama
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

# Load Llama3 model
llm = Ollama(model="llama3")

# Memory
memory = ConversationBufferMemory()
# Conversation chain
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=False
)

# Chat function
def chat_with_bot(user_input):
    response = conversation.predict(input=user_input)
    return response