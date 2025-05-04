class InapplicableMethodError(Exception):
    def __init__(self, message="Method not applicable."):
        super().__init__(self.message)
        
class DerivativeSetupError(Exception):
    def __init__(self, message="MathEnt is not in derivative state yet."):
        super().__init__(self.message)

class IntegralSetupError(Exception):
    def __init__(self, message="MathEnt is not in integral state yet."):
        super().__init__(self.message)

class UnsupportedIntegrationStep(Exception):
    def __init__(self, message="Integral step is not supported yet."):
        super().__init__(self.message)

class UnsupportedDerivativeRule(Exception):
    def __init__(self, message="Integral step is not supported yet."):
        super().__init__(self.message)
        
class MultiplePossibleVariablesError(Exception):
    def __init__(self, message="Multiple possible basis variables found."):
        super().__init__(self.message)
        
class MultipleDerivationError(Exception):
    def __init__(self, message="Deriving multiple times not supported yet."):
        super().__init__(self.message)
    
class MultipleIntegrationError(Exception):
    def __init__(self, message="Integrating multiple times not supported yet."):
        super().__init__(self.message)
    