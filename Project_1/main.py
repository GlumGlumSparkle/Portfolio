from Morse_Code_lib import *
from pynput import keyboard

is_quit = False

def encode(user_input):
    """Function encodes the input string"""
    output_string = NO_SPACE
    for item in user_input:
        if item != ONE_SPACE:
            output_string += MORSE_CODE_DICT[item] + ONE_SPACE
        else:
            output_string += TWO_SPACE
    return output_string

def decode(morse_code):
    """Function decodes Morse code"""
    global space_counter
    morse_code += ONE_SPACE
    decoded_string = NO_SPACE
    text = NO_SPACE
    for item in morse_code:
        if item != ONE_SPACE:
            space_counter = 0
            text += item
        else:
            space_counter += 1
            if space_counter == 2:
                decoded_string += ' '
            else:
                convert_to_list = list(MORSE_CODE_DICT.keys())
                find_index = list(MORSE_CODE_DICT.values()).index(text)
                decoded_string += convert_to_list[find_index]
                text = ''
    return decoded_string

def result_print(user_input, result):
    """Result printing"""
    print(user_input + "\n", result)

def quit_program(key):
    """ESC key listener"""
    global is_quit
    if key == keyboard.Key.esc:
        is_quit = True

listener = keyboard.Listener(on_press=quit_program)
listener.start()


def main():
    """Main running function"""
    global is_quit
    while not is_quit:
        choose_option = input("Please input option. 1 - Encode, 2 - Decode Morse code, ESC + ENTER - Quit:")
        if is_quit:break

        if choose_option == '1':
            user_input = input("Please input the string:").upper()
            if is_quit:break
            result = encode(user_input)
            result_print(user_input, result)
        elif choose_option == '2':
            user_input = input("Please input the string:").upper()
            if is_quit:break
            result = decode(user_input)
            result_print(user_input, result)
        else:
            print("Invalid option, ESC + ENTER Quit")
            if is_quit:break


if __name__ == '__main__':
    main()
