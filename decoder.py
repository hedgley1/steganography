from encoder import image_identity

from PIL import Image

# Extracts hidden message from an encoded image using LSB steganography

def decode(img):
    
    # Open image and initialize variables

    updated_image = image_identity(img)


    binary_result = ""

    message = ""

    byte_index = 0 # Counter: Tracks which 8-bit chunk we are reading next

    width, height = updated_image.size


    # Loop through every pixel and extract the LSB from each channel (R, G, B)
    for x in range(width):
        for y in range(height):
            pixel = updated_image.getpixel((x,y))


            channel_value = pixel[0]
            r = channel_value & 1
            binary_result+= str(r)

            channel_value = pixel[1]
            g = channel_value & 1
            binary_result += str(g)

            channel_value = pixel[2]
            b = channel_value & 1
            binary_result += str(b)

            # Convert every clean 8-bit chunk into a character
            while len(binary_result) >= (byte_index + 1) * 8:
                byte = int(binary_result[byte_index*8: (byte_index+1)*8], 2)
                character = chr(byte)
                message += character
                byte_index += 1

                # Stop when stop signal is found, print message without it
                if message.endswith('###'):
                    print(message[:-3])
                    return


          
                
decode("encoded_image.png")



            






