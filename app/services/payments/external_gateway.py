from urllib.parse import urlencode


def make_new_payment(
    amount: int,
    description: str,
    user_id: int,
    method: str,
    provider: str,
) -> str:
    base_url = f"https://{provider}.payment_link.com"

    query_params = {
        "amount": amount,
        "desc": description,
        "user": user_id,
        "method": method,
    }

    return f"{base_url}?{urlencode(query_params)}"