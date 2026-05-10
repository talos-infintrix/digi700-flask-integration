from pymodbus.client import ModbusTcpClient

DIGI700_IP = '192.168.1.70'  # Replace with your Digi700 IP address
DIGI700_PORT = 502         # Standard Modbus/TCP port

# You'll need to consult your Digi700 documentation for the correct register address
# and data type for weight. This is a placeholder.
WEIGHT_REGISTER_ADDRESS = 100 # Example register address

def get_weight():
    client = ModbusTcpClient(DIGI700_IP, port=DIGI700_PORT)
    connection = client.connect()

    if connection:
        try:
            # Read holding registers (adjust function code if needed, e.g., read_input_registers)
            # The count of registers to read depends on the data type (e.g., 2 for a 32-bit float)
            result = client.read_holding_registers(WEIGHT_REGISTER_ADDRESS, 2, unit=1) # unit=1 is common

            if not result.isError():
                # Process the result. Modbus registers return word values (16-bit).
                # If the weight is a float, you'll need to combine/decode two 16-bit words.
                # Example for a simple 32-bit float (requires proper decoding):
                # from pymodbus.payload import BinaryPayloadDecoder
                # from pymodbus.constants import Endian
                # decoder = BinaryPayloadDecoder.fromRegisters(result.registers, byteorder=Endian.Big, wordorder=Endian.Big)
                # weight = decoder.decode_32bit_float()

                # For now, let's assume a simpler integer for demonstration
                return result.registers[0] # assuming the weight is in the first register
            else:
                print(f"Modbus Error: {result}")
                return None
        except Exception as e:
            print(f"An error occurred during Modbus communication: {e}")
            return None
        finally:
            client.close()
    else:
        print(f"Failed to connect to Digi700 at {DIGI700_IP}:{DIGI700_PORT}")
        return None

if __name__ == '__main__':
    # Example usage - this won't work without a real Digi700 running Modbus TCP
    weight = get_weight()
    if weight is not None:
        print(f"Retrieved weight: {weight}")
    else:
        print("Could not retrieve weight.")
