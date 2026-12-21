def ROL(binary, positions):
    print("\nRotate Left Without Carry (ROL)")
    print("Original Number:", binary)

    for i in range(positions):
        binary = binary[1:] + binary[0]
        print("After rotation", i+1, ":", binary)

    print("Final Result:", binary)


# Rotate Left With Carry (RCL)
def RCL(binary, carry, positions):
    print("\nRotate Left With Carry (RCL)")
    print("Original Number:", binary)
    print("Initial Carry:", carry)

    for i in range(positions):
        new_carry = binary[0]
        binary = binary[1:] + carry
        carry = new_carry

        print("After rotation", i+1, ":", binary,
              "Carry:", carry)

    print("Final Result:", binary)
    print("Final Carry:", carry)


# Main Program
num = "10110110"

ROL(num, 2)

initial_carry = "0"
RCL(num, initial_carry, 2)