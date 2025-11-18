# Step 1 Importing The Required Library 
from spellchecker import SpellChecker

# Step 2 Creating The App Class 
class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self, text):
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f'Correcting "{word}" to "{corrected_word}"')
            corrected_words.append(corrected_word)

        # Step 3 Returning The Corrected Text 
        return ' '.join(corrected_words)

    # Step 4 Running The App
    def run(self):
        print("\n--- Spell Checker ---")

        while True:
            text = input('Enter text to check (or type "exit" to quit): ')

            if text.lower() == 'exit':
                print('Closing the program....')
                break

            corrected_text = self.correct_text(text)
            print(f'Corrected Text : {corrected_text}')

# Step 5 Running The Main Program
if __name__ == "__main__":
    SpellCheckerApp().run()
