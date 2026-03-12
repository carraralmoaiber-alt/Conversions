#English-Metric formulas by Carrar Almoaiber

class Converter:
    """English-Metric Conversion formulas"""
    @staticmethod
    def MitoKm(miles):
        try:
            miles = float(miles)
        except ValueError:
            raise Exception("miles must be numeric.")
        if miles < 0:
            raise ValueError("miles must be positive.")
        return round(miles * 1.60934, 3)

    @staticmethod
    def OtoGr(ounces):
        try:
            ounces = float(ounces)
        except ValueError:
            raise Exception("ounces must be numeric.")
        if ounces < 0:
            raise ValueError("ounces must be positive.")
        return round(ounces * 28.3495, 3)

    @staticmethod
    def FtoC(f):
        try:
            f = float(f)
        except ValueError:
            raise Exception("temperature must be numeric.")
        c = (f - 32) * 5 / 9
        if c < -273.15:
            raise ValueError("temperature is not possible (below 0 K).")
        return round(c, 3)

    @staticmethod
    def CtoF(c):
        try:
            c = float(c)
        except ValueError:
            raise Exception("temperature must be numeric.")
        if c < -273.15:
            raise ValueError("temperature is not possible (below 0 K).")
        f = (c * 9 / 5) + 32
        return round(f, 3)

    @staticmethod
    def MtoFt(meters):
        try:
            meters = float(meters)
        except ValueError:
            raise Exception("meters must be numeric.")
        if meters < 0:
            raise ValueError("meters must be positive.")
        return round(meters * 3.28084, 3)

    @staticmethod
    def LitoGal(liters):
        try:
            liters = float(liters)
        except ValueError:
            raise Exception("liters must be numeric.")
        if liters <= 0:
            raise ValueError("liters must be positive.")
        return round(liters * 0.264172, 3)

    @staticmethod
    def degreesK(c):
        try:
            c = float(c)
        except ValueError:
            raise Exception("temperature must be numeric.")
        k = c + 273.15
        if k < 0:
            raise ValueError("temperature is not possible (below 0 K).")
        return round(k, 3)