from dotenv import load_dotenv
from agents import Agent, Runner
load_dotenv()
#--------------------------------------
agent = Agent(
    name="my agent",
    instructions="your are a helpful assistant", 
    model="gpt-4.1-mini"
)
#------------------------------
result = Runner.run_sync(
    starting_agent=agent,
    input="plz cooking recipe  of checken biryani?"
    )

print(result.final_output)
