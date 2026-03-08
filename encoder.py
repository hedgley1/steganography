
def message_to_binary(message):
    message = message + "###"
    binary_result = ""
    
    # Convert each character to its 8-bit binary representation
    for char in message:
        binary_word = (format(ord(char), '08b'))

        binary_result += binary_word

    return binary_result

# Opening image using Pillow

from PIL import Image


def image_identity (img):

    image = Image.open(img).convert('RGB')

    return image


# Hides binary message in the image's Least Significant Bit (LSB) and saves it

def encode(img, message):
    

    binary = message_to_binary(message)
    print(binary)
    image = image_identity(img)



    width, height = image.size

    bit_index = 0

    # Loops through pixels based on image width and height
    # to change the LSB of 3 channels (R, G, B)

    for x in range(width):

        for y in range(height):
            pixel = image.getpixel((x,y))



            if bit_index < len(binary):
                channel_value = pixel[0]
                secret_bit = int(binary[bit_index])
                result = channel_value & 254
                r = result | secret_bit
                bit_index += 1


            if bit_index < len(binary):
                channel_value = pixel[1]
                secret_bit = int(binary[bit_index])
                result = channel_value & 254
                g = result | secret_bit 
                bit_index += 1


            if bit_index < len(binary):
                channel_value = pixel[2]
                secret_bit = int(binary[bit_index])
                result = channel_value & 254
                b = result | secret_bit 
                bit_index += 1


            

            image.putpixel((x,y), (r, g, b))



            if bit_index >= len(binary):
                break
        
        if bit_index >= len(binary):
            break

    # Saves encoded image with secret message
    image.save("encoded_image.png", format="PNG")

# Calls encode function (hides secret message within an image)
encode("ada.png", "this is a secret message")




        



            


