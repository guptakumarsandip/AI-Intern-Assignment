
import requests
import logging


# ==========================================
# 1. CONFIGURATION
# ==========================================

API_URL = "https://jsonplaceholder.typicode.com/posts"
TIMEOUT = 10

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ==========================================
# 2. FETCH POSTS FROM API
# ==========================================

def fetch_posts():

    logging.info("Starting API request...")

    try:
        response = requests.get(API_URL, timeout=TIMEOUT)

        # Check HTTP response status
        response.raise_for_status()

        # Convert JSON response into Python data
        posts = response.json()

        # Validate API response
        if not isinstance(posts, list):
            raise ValueError("API response is not a list.")

        logging.info("API request successful.")

        # Return first five posts
        return posts[:5]

    except requests.exceptions.Timeout:
        logging.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Unable to connect to the API.")

    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error occurred: %s", error)

    except (requests.exceptions.RequestException, ValueError) as error:
        logging.error("API request failed: %s", error)

    return None


# ==========================================
# 3. TRANSFORM API POSTS
# ==========================================

def transform_posts(posts):

    documents = []

    for post in posts:

        content = post["body"].replace("\n", " ").strip()

        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": content,
            "word_count": len(content.split())
        }

        documents.append(document)

    return documents


# ==========================================
# 4. FALLBACK MOCK DOCUMENTS
# ==========================================

def get_mock_documents():

    logging.warning("Using fallback mock documents.")

    return [
        {
            "doc_id": 101,
            "title": "Password Reset",
            "content": "Contact IT support to reset your password.",
            "word_count": 8
        },
        {
            "doc_id": 102,
            "title": "Remote Work Policy",
            "content": "Employees should follow the company remote work policy.",
            "word_count": 9
        }
    ]


# ==========================================
# 5. MAIN FUNCTION
# ==========================================

def main():

    posts = fetch_posts()

    if posts is not None:
        documents = transform_posts(posts)
    else:
        documents = get_mock_documents()

    logging.info("Total documents processed: %d", len(documents))

    print("\n========== API DOCUMENTS ==========")

    for document in documents:
        print(document)


# ==========================================
# 6. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
