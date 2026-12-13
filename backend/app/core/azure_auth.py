import os

from azure.identity.aio import (
    AzureCliCredential,
    ManagedIdentityCredential,
)


def create_azure_credential():

    auth_mode = os.getenv(
        "AZURE_AUTH_MODE", "local"
    ).lower()

    if auth_mode == "managed_identity":
        return ManagedIdentityCredential()

    if auth_mode == "local":
        return AzureCliCredential()

    raise ValueError(
        f"Unsupported authentication mode: {auth_mode}"
    )