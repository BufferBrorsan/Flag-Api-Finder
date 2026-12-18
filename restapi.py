import requests
import sys


def solve():
    print("=" * 50)
    print("       TIME-CRITICAL API AUTOMATION")
    print("=" * 50)

    # API configuration
    BASE_URL = input(
        "\nEnter API URL [http://localhost:8000]: "
    ).strip().rstrip("/")

    if not BASE_URL:
        BASE_URL = "http://localhost:8000"

    session = requests.Session()

    try:
        # STEP 1: Fetch token
        print("\n[1] Requesting token...")

        response = session.post(
            f"{BASE_URL}/api/token",
            timeout=3
        )
        response.raise_for_status()

        data = response.json()
        token = data["token"]

        print("[+] Token received")
        print(f"[+] Verification deadline: {data['verifyWithinMs']} ms")
        print(f"[+] Claim deadline: {data['claimWithinMs']} ms")

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        # STEP 2: Verify token
        print("\n[2] Verifying token...")

        response = session.post(
            f"{BASE_URL}/api/verify",
            headers=headers,
            timeout=3
        )
        response.raise_for_status()

        verify_data = response.json()
        secret = verify_data["secret"]

        print("[+] Token verified!")
        print("[+] Secret received")

        # STEP 3: Claim flag
        print("\n[3] Claiming flag...")

        response = session.post(
            f"{BASE_URL}/api/flag",
            headers=headers,
            json={"secret": secret},
            timeout=2
        )
        response.raise_for_status()

        flag = response.json()["flag"]

        print("\n" + "=" * 50)
        print("[SUCCESS] FLAG RECEIVED:")
        print(flag)
        print("=" * 50)

    except requests.exceptions.Timeout:
        print("\n[ERROR] Request timed out.")

    except requests.exceptions.RequestException as error:
        print(f"\n[ERROR] API request failed: {error}")

    except (KeyError, ValueError) as error:
        print(f"\n[ERROR] Invalid API response: {error}")

    finally:
        session.close()


if __name__ == "__main__":
    solve()
