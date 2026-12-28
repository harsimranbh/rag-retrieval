from llm import call_llm_output_validation

text1 = """
   Apple AirPods Pro cost $249.
Electronics category.
Currently available.
    """

def main():    
    product = call_llm_output_validation(text1)
    print(product)

if __name__ == "__main__":
    main()