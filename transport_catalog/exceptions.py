class CatalogError(Exception):
    pass

class WrongRouteError(CatalogError):
    pass 

class DuplicateIdError(CatalogError):
    pass

class ObjectNotFoundError(CatalogError):
    pass

class UnsupportedFormatVersionError(CatalogError):
    pass

class CorruptedFileError(CatalogError):
    pass