import emoji

text = input("Input: ").strip()

convert = emoji.emojize(text, language="alias")
print("Output:", convert)
