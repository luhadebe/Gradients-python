import sys
import struct
import math

def parse_point(s):
    """Parse a point in the format x,y=r,g,b."""
    point, color = s.split('=')
    x, y = map(int, point.split(','))
    r, g, b = map(int, color.split(','))
    return (x, y), (r, g, b)

def clamp(value):
    """Clamp a value to the range [0, 255]."""
    return max(0, min(255, value))

def lerp(a, b, t):
    """Linear interpolation between a and b."""
    return a + (b - a) * t

def generate_gradient(width, height, p1, p2):
    """Generate a linear gradient between two points."""
    (x1, y1), (r1, g1, b1) = p1
    (x2, y2), (r2, g2, b2) = p2

    gradient = []
    for y in range(height):
        for x in range(width):
            dx = x2 - x1
            dy = y2 - y1
            length = math.hypot(dx, dy)
            if length == 0:
                t = 0
            else:
                t = ((x - x1) * dx + (y - y1) * dy) / (length * length)

            r = clamp(int(lerp(r1, r2, t)))
            g = clamp(int(lerp(g1, g2, t)))
            b = clamp(int(lerp(b1, b2, t)))
            gradient.append((r, g, b))
    return gradient

def write_bmp(filename, width, height, pixels):
    """Write a BMP file with the given pixels."""
    file_size = 54 + 3 * width * height
    bmp_header = struct.pack('<2sIHHI', b'BM', file_size, 0, 0, 54)
    dib_header = struct.pack('<IIIHHIIIIII', 40, width, height, 1, 24, 0, 0, 0, 0, 0, 0)

    with open(filename, 'wb') as f:
        f.write(bmp_header)
        f.write(dib_header)
        for y in range(height - 1, -1, -1):
            for x in range(width):
                r, g, b = pixels[y * width + x]
                f.write(struct.pack('<BBB', b, g, r))

def main():
    if len(sys.argv) < 4 or sys.argv[1] == '-h' or sys.argv[1] == '--help':
        print("Usage: python gradient.py x1,y1=r1,g1,b1 x2,y2=r2,g2,b2 -o output.bmp")
        sys.exit(1)

    p1 = parse_point(sys.argv[1])
    p2 = parse_point(sys.argv[2])
    output_file = sys.argv[4]

    width, height = 100, 100
    gradient = generate_gradient(width, height, p1, p2)
    write_bmp(output_file, width, height, gradient)

if __name__ == '__main__':
    main()






