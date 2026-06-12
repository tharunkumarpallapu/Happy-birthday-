#!/usr/bin/env python3
"""
Happy Birthday Program
Displays a festive birthday message with ASCII art
"""

def print_birthday_message(name):
    """Print a happy birthday message with ASCII art"""
    
    # ASCII art banner
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║              🎉  HAPPY BIRTHDAY! 🎉                      ║
    ║                                                           ║
    ║                    🎂 🎈 🎁 🎊 🎈 🎂                     ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    
    # Birthday song
    song = """
    ♪ ♪ ♪ Happy Birthday to you! ♪ ♪ ♪
    ♪ Happy Birthday to you! ♪
    ♪ Happy Birthday, dear {name}! ♪
    ♪ Happy Birthday to you! ♪ ♪ ♪
    """.format(name=name)
    
    # Print everything
    print(banner)
    print(song)
    print("    Wishing you a day filled with joy, laughter, and wonderful memories!")
    print("    May all your dreams come true! 🌟")
    print()

def main():
    """Main function"""
    print("\n" + "="*60)
    print(" "*15 + "BIRTHDAY CELEBRATION PROGRAM")
    print("="*60 + "\n")
    
    # Get name from user
    name = input("Enter the birthday person's name: ").strip()
    
    if name:
        print("\n")
        print_birthday_message(name)
    else:
        print("\nNo name provided. Showing generic birthday message...\n")
        print_birthday_message("Friend")
    
    print("="*60)
    print(" "*20 + "Enjoy your special day! 🎉")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
