def birthday_card(name):
    print("*" * 50)
    print("*" + " " * 48 + "*")
    
    # Balloons ASCII Art
    print("*   🎈   🎈   🎈".ljust(48) + " *")
    print("*   |    |    |".ljust(48) + " *")
    print("*   |    |    |".ljust(48) + " *")
    
    print("*" + " " * 48 + "*")
    
    # Message body
    message = f"Happy Birthday, {name}!"
    print(f"*{message.center(48)}*")
    print(f"*{'Wishing you joy, cake, and surprises!'.center(48)}*")
    
    print("*" + " " * 48 + "*")
    
    # Footer
    print("*" + "\tFrom all of us! 🎉".ljust(48) + "*")
    print("*" + " " * 48 + "*")
    print("*" * 50)

# Example usage
birthday_card("Vennila")
