"""
Social Media Hashtag Extractor
- Extract hashtags from post text
- Uses character iteration + slicing
- Also uses split() + membership check
"""

def extract_hashtags(text):
    hashtags = []

    # Method 1: Using split() and membership check
    for word in text.split():
        if "#" in word:
            # Hashtag starts at '#', slice until word end
            pos = word.find("#")
            tag = word[pos:]
            hashtags.append(tag)

    return hashtags

def extract_hashtags_iter(text):
    hashtags = []
    i = 0
    while i < len(text):
        if text[i] == "#":
            # Start of a hashtag
            start = i
            # Move until space or end of text
            while i < len(text) and text[i] not in (" ", "\n", "\t", ",", "."):
                i += 1
            hashtags.append(text[start:i])
        else:
            i += 1
    return hashtags


# Main program
if __name__ == "__main__":
    post = input("Enter your social media post: ")

    # Extract using both methods
    tags_split = extract_hashtags(post)
    tags_iter = extract_hashtags_iter(post)

    print("\n📌 Hashtags using split():", tags_split)
    print("📌 Hashtags using iteration:", tags_iter)
