class BMS_ECU:

    def __init__(self, voltage, temperature):

        self.voltage = voltage
        self.temperature = temperature

        self.communication_status = "ACTIVE"

    def check_voltage(self):

        if 9.0 <= self.voltage <= 16.0:
            return "PASS"

        return "FAIL"

    def check_temperature(self):

        if -40 <= self.temperature <= 85:
            return "PASS"

        return "FAIL"

    def check_communication(self):

        if self.communication_status == "ACTIVE":
            return "PASS"

        return "FAIL"

    def check_battery_voltage(self, cell_voltage):

        if 2.5 <= cell_voltage <= 4.2:
            return "PASS"

        return "FAIL"