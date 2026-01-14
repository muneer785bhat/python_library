def reverse(text:str)->str:
    """Reverse te given string .
    Args: text(str):input string 
    Returns :Reversed String"""
    return text[::-1]

def palindrome(text:str)->bool:
    """Checks if a given string is palindrome"""

    clean = text.revesed.lower().replace(" ","")
    return clean ==clean[::-1]