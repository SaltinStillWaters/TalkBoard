import sympy
from .math_errors import InapplicableMethodError, MultiplePossibleVariablesError, UnsupportedDerivativeRule

class Derivative:
    def __init__(self, expr : sympy.Expr, variable : sympy.Expr = None):
        self.expr = expr
        self.variables = expr.free_symbols
        self.valid = True
        count = len(self.variables)
        if count != 1:
            self.valid = False
            if count > 1:
                raise MultiplePossibleVariablesError()
            elif count < 1:
                raise InapplicableMethodError('No variables found in the expression.')
        self.variable = list(self.variables)[0]
    
    def is_valid(self):
        return self.valid
    
    def substitute(self, expr, subs):
        if expr in subs:
            return subs[expr]
        if expr.is_Atom:
            return subs.get(expr, expr)
        
        if isinstance(expr, sympy.Add):
            return sympy.Add(*[self.substitute(arg, subs) for arg in expr.args], evaluate=False)
        elif isinstance(expr, sympy.Mul):
            return sympy.Mul(*[self.substitute(arg, subs) for arg in expr.args], evaluate=False)
        elif isinstance(expr, sympy.Pow):
            return sympy.Pow(*[self.substitute(arg, subs) for arg in expr.args], evaluate=False)
        elif isinstance(expr, sympy.Derivative):
            return subs.get(expr, expr)
        else:
            args = [self.substitute(arg, subs) for arg in expr.args]
            return expr.func(*args, evaluate=False)
    
    def is_constant(self, expr):
        return self.variable not in expr.free_symbols
    
    def product_rule(self):
        symbolic_funcs = []
        subs_dict = {}
        
        if not isinstance(self.expr, sympy.Mul):
            raise InapplicableMethodError('Product Rule not applicable.')
        
        self.args = list(self.expr.args)
        
        final_args = [[]]
        for arg in self.args:
            final_args[-1].append(arg)
            if not self.is_constant(arg):
                final_args.append([])
        if len(final_args) < 3:
            return None, sympy.diff(self.expr, self.variable), []

        final_args[-2].extend(final_args[-1])
        final_args.pop()
        
        self.args = []
        
        for arg in final_args:
            if len(arg) > 1:
                self.args.append(sympy.Mul(*arg))
            else:
                self.args.append(arg[0])
        
        subs = []
        
        for i, factor in enumerate(self.args):
            f = sympy.Function(f'f{i}')(self.variable)
            subs.append(sympy.Eq(f, factor))
            symbolic_funcs.append(f)
            subs_dict[f] = factor
            subs_dict[sympy.Derivative(f, self.variable)] = sympy.diff(factor, self.variable)
            
        for eq in subs[:]:
            subs.append(sympy.Eq(sympy.Derivative(eq.lhs, self.variable), sympy.diff(eq.rhs, self.variable)))
        
        symbolic_product = sympy.Mul(*symbolic_funcs)
        function_form = sympy.diff(symbolic_product, self.variable)

        symbolic_form = self.substitute(function_form, subs_dict)

        return function_form, symbolic_form, subs
    
    def quotient_rule(self):
        if not isinstance(self.expr, sympy.Mul):
            raise InapplicableMethodError('Quotient Rule not applicable.')
        
        self.args = list(self.expr.args)
        
        if len(self.expr.args) != 2:
            raise InapplicableMethodError("Quotient Rule can only accomodate two arguments.")
        
        if sum(not self.is_constant(arg) for arg in self.args) < 2:
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable)
        
        numerator = self.args[0]
        denominator = self.args[1]
        
        if isinstance(denominator, sympy.Pow) and denominator.exp == -1:
            denominator = denominator.base
        else:
            numerator, denominator = numerator, sympy.Pow(denominator, -1, evaluate=False)
        
        f = sympy.Function('f')(self.variable)
        g = sympy.Function('g')(self.variable)
        
        subs_dict = {f: numerator, g: denominator, sympy.Derivative(f, self.variable): sympy.diff(numerator, self.variable), sympy.Derivative(g, self.variable): sympy.diff(denominator, self.variable)}
        
        subs = [sympy.Eq(f, numerator), sympy.Eq(g, denominator), sympy.Eq(sympy.Derivative(f, self.variable), sympy.diff(numerator, self.variable)), sympy.Eq(sympy.Derivative(g, self.variable), sympy.diff(denominator, self.variable))]
        
        function_form = sympy.Add(sympy.Mul(g, sympy.Derivative(f, self.variable), evaluate=False), -sympy.Mul(f, sympy.Derivative(g, self.variable), evaluate = False), evaluate=False) / (g**2)
        
        symbolic_form = self.substitute(function_form, subs_dict)
        
        return function_form, symbolic_form, subs
    
    def power_rule(self):
        if not isinstance(self.expr, sympy.Pow):
            raise InapplicableMethodError('Power Rule not applicable.')
        
        self.args = list(self.expr.args)
        
        base = self.args[0]
        exponent = self.args[1]
        
        if not self.is_constant(base) and not self.is_constant(exponent):
            raise UnsupportedDerivativeRule('Both base and exponent are variables. Not supported yet.')
        
        if not self.is_constant(exponent):
            return self.exponential_rule()
        
        if self.is_constant(base):
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable), []
        
        f = sympy.Function('f')(self.variable)
        
        diff = sympy.diff(base, self.variable)
        
        subs_dict = {f: base, sympy.Derivative(f, self.variable): diff}
        
        function_form = exponent * (sympy.Pow(base, sympy.Add(exponent, -1, evaluate=False))) * sympy.Derivative(f, self.variable)
        symbolic_form = self.substitute(function_form, subs_dict)
        
        return function_form, symbolic_form, []

    def exponential_rule(self):
        if isinstance(self.expr, sympy.exp):
            return self.chain_rule()
        
        if not isinstance(self.expr, sympy.Pow):
            raise InapplicableMethodError('Exponential Rule not applicable.')
        
        self.args = list(self.expr.args)
        
        base = self.args[0]
        exponent = self.args[1]
        
        if not self.is_constant(base) and not self.is_constant(exponent):
            raise UnsupportedDerivativeRule('Both base and exponent are variables. Not supported yet.')
        
        if not self.is_constant(base):
            return self.power_rule()
        
        if self.is_constant(exponent):
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable)
        
        f = sympy.Function('f')(self.variable)
        
        diff = sympy.diff(exponent, self.variable)
        
        subs_dict = {f: exponent, sympy.Derivative(f, self.variable): diff}
        
        subs = [sympy.Eq(f, exponent), sympy.Eq(sympy.Derivative(f, self.variable), diff)]
        
        function_form = base ** exponent * sympy.ln(base) * sympy.Derivative(f, self.variable)
        symbolic_form = self.substitute(function_form, subs_dict)
        
        return function_form, symbolic_form, subs
        
    
    def chain_rule(self, depth = 0, subs = None):
        # if isinstance(self.expr, sympy.Pow):
        #     return self.power_rule()
        if isinstance(self.expr, sympy.Mul) or isinstance(self.expr, sympy.Add):
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable), []
        elif isinstance(self.expr, sympy.Function) or isinstance(self.expr, sympy.Pow):
            self.args = list(self.expr.args)
            
            inner_function_form = None
            inner_symbolic_form = None
            
            if subs is None:
                subs = []
                
            f = sympy.Function(f'f{depth}')(self.variable)
            subs.append(sympy.Eq(f, self.args[0]))
            temp_subs_dict = {self.args[0] : f}
            temp_function_form = self.substitute(self.expr, temp_subs_dict)
            subs.append(sympy.Eq(sympy.Derivative(self.expr, self.variable), sympy.Derivative(temp_function_form, self.variable)))
            
            if isinstance(self.expr, sympy.Function):
                function_form = sympy.diff(self.expr.func(f))
            else:
                function_form = sympy.diff(self.expr.func(f, self.args[1]))
            subs.append(sympy.Eq(sympy.Derivative(self.expr, self.variable), function_form))
            temp_subs_dict = {f: self.args[0]}
            temp_function_form = self.substitute(function_form, temp_subs_dict)
            subs.append(sympy.Eq(sympy.Derivative(self.expr, self.variable), temp_function_form))
            subs.append(sympy.Eq(sympy.Derivative(f, self.variable), sympy.Derivative(self.args[0], self.variable)))
            
            
            if isinstance(self.args[0], sympy.Function):
                inner_function_form, inner_symbolic_form, _ = Derivative(self.args[0], self.variable).chain_rule(depth+1, subs)
            
            if inner_symbolic_form is None:
                inner_symbolic_form = sympy.diff(self.args[0], self.variable)
                subs.append(sympy.Eq(sympy.Derivative(f, self.variable), inner_symbolic_form))
            
            
            subs_dict = {f: self.args[0], sympy.Derivative(f, self.variable) : inner_symbolic_form}
            symbolic_form = self.substitute(function_form, subs_dict)
            
            subs.append(sympy.Eq(temp_function_form, symbolic_form))
            
            if inner_function_form is not None:
                subs_dict = {sympy.Derivative(f, self.variable) : inner_function_form}
                function_form = self.substitute(function_form, subs_dict)
            
            return function_form, symbolic_form, subs
        else:
            raise UnsupportedDerivativeRule()