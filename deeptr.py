from my_package.deep_mod import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print("--- Deep Translator Module Demo ---")
    
    text = "Добрий день, світ!"
    src = "uk"
    dest = "en"
    
    # 1. Переклад
    print(f"\nTranslating '{text}' from {src} to {dest}:")
    print(TransLate(text, src, dest))
    
    # 2. Визначення мови
    print(f"\nDetecting language for '{text}':")
    print(LangDetect(text, "all"))
    
    # 3. Код мови
    print(f"\nCode for 'German': {CodeLang('German')}")
    print(f"Language for 'es': {CodeLang('es')}")
    
    # 4. Список мов
    print("\nLanguage List demo:")
    LanguageList("screen", "Hello")

if __name__ == "__main__":
    main()