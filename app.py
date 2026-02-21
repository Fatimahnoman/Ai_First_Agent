# ----------------------------------- FIRST PROJECT : "Creating AI Agent" ----------------------------------------------

from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from agents import RunConfig

gemini_api_key = "AIzaSyBVlOnRdvgLN9sXCF1pWIrmX3zkAER"
#Reference: https://ai.google.dev/gemini-api/docs/openai
client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

config = RunConfig(
    model=model,
    model_provider=client,
    tracing_disabled=True
)

agent = Agent(
    name = "Translator Agent" ,
    instructions = "You are a helpful translator agent your work is to translate Roman urdu sentences into english and english into urdu"
)


result = Runner.run_sync(
    starting_agent=agent, 
    input="Har k jeetna wala ko bazigar khta h", 
    run_config=config
    )

print(result.final_output)

# # Code within the code,
# # Functions calling themselves,
# # Infinite loop's dance.
# if __name__ == "__main__":  # name guard
#    main()