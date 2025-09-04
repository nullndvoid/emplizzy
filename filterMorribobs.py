import bs4
from bs4 import BeautifulSoup
import re

# Load the HTML file
with open('questionnaire.html', 'r', encoding='utf-8') as file:
    html_content = file.read()

# Parse the HTML
soup = BeautifulSoup(html_content, 'html.parser')

# Find all divs with class 'sjt'
sjt_divs = soup.find_all('div', class_='sjt')

prompt = """For each numbered question, I need to rank each of the following choices into first, second, and third best choices.
Respond in tabled format, with columns "Question", "1st Choice", "2nd Choice", "3rd Choice". In each cell, just write the question or choice number without any extra text.

The input is as follows:

"""

for i, div in enumerate(sjt_divs, 1):
    # The first span in the question is the question text.
    question_text = div.find('span').get_text(strip=True).replace('\n', ' ')
    # Remove extraneous spaces using regex.
    question_text = re.sub(r'\s+', ' ', question_text).strip()
    question_text = re.sub(r'\*.?Situation.[1-9]0?.\-', '', question_text).strip()
    
    prompt += f"{i}. {question_text}\n"

    # Now to find the answers associated with this question.
    # Take next 3 th with class 'c-complete-questionnaire__table-question'.
    answer_ths = div.find_all_next('th', class_='c-complete-questionnaire__table-question', limit=3)
    for i, th in enumerate(answer_ths, 1):
        answer_text = th.get_text(strip=True).replace('\n', ' ')
        answer_text = re.sub(r'\s+', ' ', answer_text).strip()
        
        prompt += f"\t{i}\t{answer_text}\n"


print(prompt)