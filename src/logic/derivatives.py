import sympy

class Derivative:
    def __init__(self, expr : sympy.Expr):
        self.expr = expr
        self.variables = expr.free_symbols
        self.valid = True
        if len(self.variables) != 1:
            print("Multiple variables found, multiple variable derivatives not supported.")
            return
        self.variable = list(self.variables)[0]
    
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
            return expr.func(*expr.args, evaluate=False)
    
    def is_constant(self, expr):
        return self.variable not in expr.free_symbols
    
    # Returns None if not applicable
    def product_rule(self):
        symbolic_funcs = []
        subs = {}
        
        if not isinstance(self.expr, sympy.Mul):
            return None, None
        
        self.args = list(self.expr.args)
        
        if sum(not self.is_constant(arg) for arg in self.args) < 2:
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable)
        
        for i, factor in enumerate(self.args):
            f = sympy.Function(f'f{i}')(self.variable)
            symbolic_funcs.append(f)
            subs[f] = factor
            subs[sympy.Derivative(f, self.variable)] = sympy.diff(factor, self.variable)
        
        symbolic_product = sympy.Mul(*symbolic_funcs)
        function_form = sympy.diff(symbolic_product, self.variable)

        symbolic_form = self.substitute(function_form, subs)

        return function_form, symbolic_form
        
    def quotient_rule(self):
        if not isinstance(self.expr, sympy.Mul):
            return None, None
        
        self.args = list(self.expr.args)
        
        if len(self.expr.args) != 2:
            return None, None
        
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
        
        subs = {f: numerator, g: denominator, sympy.Derivative(f, self.variable): sympy.diff(numerator, self.variable), sympy.Derivative(g, self.variable): sympy.diff(denominator, self.variable)}
        
        function_form = sympy.Add(sympy.Mul(g, sympy.Derivative(f, self.variable), evaluate=False), -sympy.Mul(f, sympy.Derivative(g, self.variable), evaluate = False), evaluate=False) / (g**2)
        symbolic_form = self.substitute(function_form, subs)
        
        return function_form, symbolic_form
    
    def power_rule(self):
        if not isinstance(self.expr, sympy.Pow):
            return None, None
        
        self.args = list(self.expr.args)
        
        base = self.args[0]
        exponent = self.args[1]
        
        if not self.is_constant(exponent):
            return None, None
        
        if self.is_constant(base):
            return sympy.diff(self.expr, self.variable), sympy.diff(self.expr, self.variable)
        
        f = sympy.Function('f')(self.variable)
        subs = {f: base, sympy.Derivative(f, self.variable): sympy.diff(base, self.variable)}
        
        function_form = exponent * (f**sympy.Add(exponent, -1, evaluate=False)) * sympy.Derivative(f, self.variable)
        symbolic_form = self.substitute(function_form, subs)
        
        return function_form, symbolic_form
        
    def chain_rule(self):
        if isinstance(self.expr, sympy.Pow):
            return self.power_rule()
        elif isinstance(self.expr, sympy.Mul) or isinstance(self.expr, sympy.Add):
            return None, None
        elif isinstance(self.expr, sympy.Function):
            self.args = list(self.expr.args)
            f = sympy.Function('f')(self.variable)
            subs = {f: self.args[0], sympy.Derivative(f, self.variable): sympy.diff(self.args[0], self.variable)}
            function_form = sympy.diff(self.expr.func(f))
            symbolic_form = self.substitute(function_form, subs)
            return function_form, symbolic_form
        else:
            return None, None
    
        

sample = 'sin(x**2)'
sympy_ver = sympy.parse_expr(sample, evaluate=False)

deriv = Derivative(sympy_ver)
function_form, symbolic_form = deriv.chain_rule()
print(function_form)
print(symbolic_form)
print(symbolic_form.simplify())