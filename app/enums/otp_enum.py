from enum import Enum


class OTPPurpose(str, Enum):
    REGISTER = "register"
    FORGOT_PASSWORD = "forgot_password"