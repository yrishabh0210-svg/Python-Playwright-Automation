VALID_USER = {
    "username": "standard_user",
    "password": "secret_sauce",
}

# (username, password, expected_error_message, test_id)
NEGATIVE_LOGIN_CASES = [
    (
        "invalid_user",
        "wrong_password",
        "Epic sadface: Username and password do not match any user in this service",
        "invalid_credentials",
    ),
    (
        "locked_out_user",
        "secret_sauce",
        "Epic sadface: Sorry, this user has been locked out.",
        "locked_out_user",
    ),
    (
        "",
        "secret_sauce",
        "Epic sadface: Username is required",
        "empty_username",
    ),
    (
        "standard_user",
        "",
        "Epic sadface: Password is required",
        "empty_password",
    ),
    (
        "",
        "",
        "Epic sadface: Username is required",
        "empty_both_fields",
    ),
]
