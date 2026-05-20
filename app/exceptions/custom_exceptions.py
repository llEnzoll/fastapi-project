"""Custom exception classes."""


class CustomExceptionA(Exception):
    """Custom Exception A - I'm a teapot.
    
    This exception returns status code 418 (I'm a teapot).
    """
    
    def __init__(self, detail: str = "I'm a teapot"):
        """Initialize exception with detail message.
        
        Args:
            detail: Error detail message.
        """
        self.detail = detail
        self.status_code = 418
        self.error_type = "im_a_teapot"
        super().__init__(self.detail)


class CustomExceptionB(Exception):
    """Custom Exception B - Unavailable For Legal Reasons.
    
    This exception returns status code 451 (Unavailable For Legal Reasons).
    """
    
    def __init__(self, detail: str = "Unavailable for legal reasons"):
        """Initialize exception with detail message.
        
        Args:
            detail: Error detail message.
        """
        self.detail = detail
        self.status_code = 451
        self.error_type = "unavailable_for_legal_reasons"
        super().__init__(self.detail)