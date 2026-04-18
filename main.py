import os
from src.utils import get_openai_api_key
from src.crew import build_customer_support_crew

def main():
    # 1. Load the OpenAI API Key from .env
    # This throws an error if not found, prompting the user to set it up.
    openai_api_key = get_openai_api_key()
    
    # Ensure OPENAI_MODEL_NAME is set to use the desired model, default to what was in the original notebook 
    os.environ["OPENAI_MODEL_NAME"] = 'gpt-3.5-turbo'
    
    # 2. Build the Crew
    crew = build_customer_support_crew()
    
    # 3. Define the inputs
    inputs = {
        "customer": "DeepLearningAI",
        "person": "Andrew Ng",
        "inquiry": (
            "I need help with setting up a Crew and kicking it off, specifically "
            "how can I add memory to my crew? Can you provide guidance?"
        )
    }

    print("Kicking off the Customer Support Crew...")
    print("-----------------------------------------")
    
    # 4. Kickoff Execution
    result = crew.kickoff(inputs=inputs)
    
    print("\n-----------------------------------------")
    print("Result from the Crew Execution:")
    print("-----------------------------------------")
    print(result)

if __name__ == "__main__":
    main()
