import os
from dotenv import load_dotenv
from ibm_watsonx_ai.foundation_models import Model
from ibm_watsonx_ai import Credentials

load_dotenv()

def get_ibm_model():
    credentials = Credentials(
        url=os.getenv("IBM_URL"),
        api_key=os.getenv("IBM_API_KEY")
    )

    model = Model(
        model_id="ibm/granite-3-8b-instruct",
        credentials=credentials,
        project_id=os.getenv("IBM_PROJECT_ID")
    )
    return model

def ask_model(prompt):
    model = get_ibm_model()
    response = model.generate_text(prompt=prompt, max_new_tokens=200)
    return response