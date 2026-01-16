"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Middleware: Request ID Middleware
# Slug: request_id_middleware
async def request_id_middleware(request: Request) -> Dict[str, Any]:
    """
    Request ID Middleware
    Generated from middleware ID: mid_8a172506c86d4e0e84c098b24a686497
    """
    try:
        from fastapi import FastAPI, Request, Response
        import os
        import uuid
        import json
        from typing import Optional, Dict, Any

        def setup_request_id_middleware(app: FastAPI) -> FastAPI:
            """
            Setup Request ID middleware with configurable ID type and custom profile
            """

            # Get configuration from environment variables
            id_type = os.getenv("REQUEST_ID_TYPE", "uuid").lower()
            custom_profile_json = os.getenv("REQUEST_ID_CUSTOM_PROFILE", "")
            header_name = os.getenv("REQUEST_ID_HEADER_NAME", "X-Request-ID")

            # Parse custom profile if provided
            custom_profile: Optional[Dict[str, Any]] = None
            if custom_profile_json:
                try:
                    custom_profile = json.loads(custom_profile_json)
                except json.JSONDecodeError:
                    custom_profile = None

            # Validate ID type
            valid_id_types = ["uuid", "x-request-id", "custom"]
            if id_type not in valid_id_types:
                id_type = "uuid"

            def generate_request_id(request: Request) -> str:
                """
                Generate or extract request ID based on configured ID type
                """
                if id_type == "x-request-id":
                    # Use existing X-Request-ID header if present, otherwise generate UUID
                    existing_id = request.headers.get(
                        "X-Request-ID"
                    ) or request.headers.get("x-request-id")
                    if existing_id:
                        return existing_id
                    return str(uuid.uuid4())

                elif id_type == "custom" and custom_profile:
                    # Use custom profile to generate ID
                    # Custom profile can specify:
                    # - prefix: string prefix for the ID
                    # - suffix: string suffix for the ID
                    # - format: "uuid" or "hex" or "numeric"
                    # - length: length for hex/numeric formats

                    prefix = custom_profile.get("prefix", "")
                    suffix = custom_profile.get("suffix", "")
                    format_type = custom_profile.get("format", "uuid").lower()
                    length = int(custom_profile.get("length", 16))

                    if format_type == "uuid":
                        generated_id = str(uuid.uuid4())
                    elif format_type == "hex":
                        generated_id = uuid.uuid4().hex[:length]
                    elif format_type == "numeric":
                        # Generate numeric ID from UUID
                        generated_id = str(uuid.uuid4().int)[:length]
                    else:
                        generated_id = str(uuid.uuid4())

                    # Combine prefix, generated ID, and suffix
                    return f"{prefix}{generated_id}{suffix}"

                else:
                    # Default: generate UUID
                    return str(uuid.uuid4())

            @app.middleware("http")
            async def request_id_middleware(request: Request, call_next):
                # Generate or extract request ID
                request_id = generate_request_id(request)

                # Store request ID in request state for use in other middleware/handlers
                request.state.request_id = request_id

                # Process request
                response = await call_next(request)

                # Add request ID to response headers
                response.headers[header_name] = request_id

                return response

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: Compression Middleware
# Slug: compression_middleware
async def compression_middleware(request: Request) -> Dict[str, Any]:
    """
    Compression Middleware
    Generated from middleware ID: mid_98b2fa7f65844ce6906206d02dc718f3
    """
    try:
        from fastapi import FastAPI, Request, Response
        import os
        import gzip
        import brotli
        from typing import Optional

        def setup_compression_middleware(app: FastAPI) -> FastAPI:
            """
            Setup Compression middleware with configurable compression type, minimum size, and quality
            """

            # Get configuration from environment variables
            compression_type = os.getenv("COMPRESSION_TYPE", "gzip").lower()
            minimum_size_bytes = int(
                os.getenv("COMPRESSION_MINIMUM_SIZE_BYTES", "1000")
            )
            quality = int(os.getenv("COMPRESSION_QUALITY", "6"))

            # Validate compression type
            if compression_type not in ["gzip", "brotli"]:
                compression_type = "gzip"

            # Clamp quality values
            # Gzip: 0-9 (map 0-11 to 0-9)
            # Brotli: 0-11
            if compression_type == "gzip":
                quality = max(0, min(9, quality))
            else:  # brotli
                quality = max(0, min(11, quality))

            @app.middleware("http")
            async def compression_middleware(request: Request, call_next):
                # Process request
                response = await call_next(request)

                # Check if response should be compressed
                # Only compress if response has a body and meets minimum size requirement
                if response.status_code < 200 or response.status_code >= 300:
                    return response

                # Check Accept-Encoding header to see what client supports
                accept_encoding = request.headers.get("Accept-Encoding", "").lower()

                # Determine which compression to use based on client support and config
                use_compression = False
                encoding = None

                if compression_type == "brotli" and "br" in accept_encoding:
                    use_compression = True
                    encoding = "br"
                elif compression_type == "gzip" and (
                    "gzip" in accept_encoding or "*" in accept_encoding
                ):
                    use_compression = True
                    encoding = "gzip"
                elif compression_type == "brotli" and (
                    "gzip" in accept_encoding or "*" in accept_encoding
                ):
                    # Fallback to gzip if brotli not supported
                    use_compression = True
                    encoding = "gzip"
                    compression_type_used = "gzip"
                else:
                    return response

                # If already compressed, do nothing
                if response.headers.get("Content-Encoding"):
                    return response

                # Read response body
                response_body = b""
                async for chunk in response.body_iterator:
                    response_body += chunk

                # Helper to build an uncompressed response when we've already consumed the iterator
                def build_uncompressed_response() -> Response:
                    uncompressed_response = Response(
                        content=response_body,
                        status_code=response.status_code,
                        headers=dict(response.headers),
                        media_type=response.media_type,
                    )
                    # Ensure no Content-Encoding and correct Content-Length
                    if "Content-Encoding" in uncompressed_response.headers:
                        del uncompressed_response.headers["Content-Encoding"]
                    uncompressed_response.headers["Content-Length"] = str(
                        len(response_body)
                    )
                    return uncompressed_response

                # Check if body meets minimum size requirement
                if len(response_body) < minimum_size_bytes:
                    return build_uncompressed_response()

                # Compress the body
                try:
                    if encoding == "br":
                        compressed_body = brotli.compress(
                            response_body, quality=quality
                        )
                    else:  # gzip
                        compressed_body = gzip.compress(
                            response_body, compresslevel=quality
                        )

                    # Only use compression if it actually reduces size
                    if len(compressed_body) >= len(response_body):
                        return build_uncompressed_response()

                    # Create new response with compressed body
                    compressed_response = Response(
                        content=compressed_body,
                        status_code=response.status_code,
                        headers=dict(response.headers),
                        media_type=response.media_type,
                    )

                    # Set compression headers
                    compressed_response.headers["Content-Encoding"] = encoding
                    compressed_response.headers["Content-Length"] = str(
                        len(compressed_body)
                    )

                    # Remove Content-Length from original if it exists (we've set a new one)
                    if "Content-Length" in compressed_response.headers:
                        compressed_response.headers["Content-Length"] = str(
                            len(compressed_body)
                        )

                    return compressed_response

                except Exception:
                    # If compression fails, return original response
                    return build_uncompressed_response()

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute request_id_middleware
    middleware_result = await request_id_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    # Execute compression_middleware
    middleware_result = await compression_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
