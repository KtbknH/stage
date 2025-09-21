from .database import getConnexion
from .request import get_history_session


def organiserSession():
    """
    Organiser session
    """
    pass

def historiqueSession(date):
    """
    Historique session
    """
    get_history_session(date)
