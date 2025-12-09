from my_package.google_mod import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print("--- Google Module Demo ---")
    
    text = "Hello, how are you?"
    src = "en"
    dest = "uk"
    
    print(f"\nTranslating '{text}' from {src} to {dest}:")
    print(TransLate(text, src, dest))
    
    print(f"\nDetecting language for '{text}':")
    print(LangDetect(text, "all"))
    
    print(f"\nCode for 'Ukrainian': {CodeLang('Ukrainian')}")
    print(f"Language for 'fr': {CodeLang('fr')}")
    
    print("\nLanguage List (first few items demo):")
    LanguageList("screen", "Good morning")

if __name__ == "__main__":
    main()