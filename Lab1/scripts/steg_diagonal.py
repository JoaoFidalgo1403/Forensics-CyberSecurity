from PIL import Image

def get_pixel_bits(r,g,b, n_bits):
    # Binary strings (8-bit)
        rb = format(r, '08b')
        gb = format(g, '08b')
        bb = format(b, '08b')

        rb_cut = rb[-n_bits:]
        gb_cut = gb[-n_bits:]
        bb_cut = bb[-n_bits:]

        return rb_cut + gb_cut + bb_cut

        

def steg_image(path, n_bits):
    img = Image.open(path).convert("RGB")
    pixels = img.load()

    width, height = img.size
    #print("Image size:", width, "x", height)
    #print("Using n_bits =", n_bits)
    bits = ""
    total = 0

    # "Changes diagonal"
    while total < height:
        # "Goes through the diagonal"
        for a in range(total+1):
            y = a
            x = total - a

            pixel_bits = get_pixel_bits(*pixels[y,x], n_bits=n_bits)
            bits += pixel_bits
        
        total += 1
    
    return bits

def bits_to_file(bits, out_path):
    # Trim to multiple of 8
    if len(bits) % 8 != 0:
        bits = bits[: len(bits) - (len(bits) % 8)]

    # Convert every 8 bits into a byte
    data = bytearray()
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        data.append(int(byte, 2))

    # Write to file
    with open(out_path, "wb") as f:
        f.write(data)

if __name__ == "__main__":
    # example usage
    bits = steg_image("RaceCar.png", n_bits=4)
    bits_to_file(bits, "Hidden_Reddit_from_RaceCar.png")
    print("[+] Successfully extracted file.")