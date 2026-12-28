from extractor import extract_person, extract_person1
from llm import call_llm_output_validation

text1 = """
    Hey there!

    I'm John Smith.
    I work at Microsoft.

    You can reach me at
    john.smith@microsoft.com

    Currently living in Seattle.
    """

def main():
    text = """
    John Doe is a software engineer at OpenAI. He can be reached at john.doe@openai.com.
    """
    
    #person = extract_person(text)
    person = extract_person1(text1)
    print(person)

def test():
    call_llm_output_validation(text1)

if __name__ == "__main__":
    main()
    test()