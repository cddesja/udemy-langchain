import os
import requests
import urllib3
from dotenv import load_dotenv

# Disable SSL warnings when using verify=False
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()

def scrape_linkedin_profile(linkedin_profile_url: str, mock: bool = False):
    """scrape information from LinkedIn profile,
    Manually scrape the information from the LinkedIn profile"""

    if mock:
        linkedin_profile_url = "https://gist.githubusercontent.com/cddesja/ac335a073be2d1acdc7e310e53cae93a/raw/61faa7ea8c5e0406634e5cf336b360c8b0ffb750/okan-bulut-scrapin.json"
        response = requests.get(
            linkedin_profile_url,
            timeout=10,
            verify=False  # Disable SSL verification for development
            )

    else:
        api_endpoint = "https://api.scrapin.io/v1/enrichment/profile"
        params = {
            "apikey": os.environ.get("SCRAPIN_API_KEY"),
            "linkedInUrl": linkedin_profile_url,
        }
        response = requests.get(
            api_endpoint, 
            params=params, 
            timeout=10,
            verify=False  # Disable SSL verification for development
        )
        
    data = response.json().get("person")
    
    data = {
        k: v 
        for k, v in data.items()
        if v is not ([], "", None)
        and k not in ["certifications"]
    }
    
    return data
        #return response.text


if __name__ == "__main__":
    print(
        scrape_linkedin_profile(
            "https://www.linkedin.com/in/eden-marco",
            mock=True,
            )
        )