import pyperclip

text = pyperclip.paste()

lines = text.split('\n')

#print(lines)
new_lines = []
for line in lines:
    new_lines.append('- ' + line)

new_text = '\n'.join(new_lines)

pyperclip.copy(new_text)