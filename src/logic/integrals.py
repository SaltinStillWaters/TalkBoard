import sympy
import sympy.integrals.manualintegrate as mi
from .math_errors import UnsupportedIntegrationStep, MultiplePossibleVariablesError

class Integral:
    def __init__(self, expr : sympy.Expr, var_of_integration : sympy.Expr = None):
        self.expr = expr
        self.variables = expr.free_symbols
        self.valid = True
        self.steps = []
        if var_of_integration is not None:
            self.variable = var_of_integration
        else:
            if len(self.variables) != 1:
                self.valid = False
                raise MultiplePossibleVariablesError()
            self.variable = list(self.variables)[0]
        
        if isinstance(self.variable, sympy.core.containers.Tuple):
            self.variable = self.variable[0]
            
    def get_steps(self):
        if isinstance(self.variable, sympy.core.containers.Tuple):
            self.variable = self.variable[0]
        steps = mi.integral_steps(self.expr, self.variable)
        return steps
    
    def get_result(self):
        return sympy.Integral(self.expr, self.variable).doit()
    
    def steps_to_expr(self, rule, show_preview = True):
        if isinstance(rule, mi.AddRule):
            added = []
            for s in rule.substeps:
                self.steps_to_expr(s)
                if isinstance(self.steps[-1], sympy.Eq):
                    sec = self.steps[-1].rhs
                else:
                    sec = self.steps[-1]
                added.append(sec)
            expr = added[0]
            for i in range(0, len(added)-1):
                expr = expr + added[i+1]
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), expr))
            

        elif isinstance(rule, mi.ConstantTimesRule):
            if show_preview:
                self.steps.append(sympy.Integral(rule.integrand, rule.variable))
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.Mul(rule.constant, sympy.Integral(rule.other, rule.variable))))
            self.steps_to_expr(rule.substep)
            if isinstance(self.steps[-1], sympy.Eq):
                sec = self.steps[-1].rhs
            else:
                sec = self.steps[-1]
            self.steps.append(sympy.Eq(sympy.Mul(rule.constant, sympy.Integral(rule.other, rule.variable)), rule.constant * sec))
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), rule.constant * sec))

        elif isinstance(rule, mi.PartsRule):
            if show_preview:
                self.steps.append(sympy.Integral(rule.integrand, rule.variable))
            self.steps.append(sympy.Eq(sympy.sympify('u'), rule.u))
            du = sympy.diff(rule.u, rule.variable)
            self.steps.append(sympy.Eq(sympy.sympify('du'), du))
            self.steps.append(sympy.Eq(sympy.sympify('dv'), rule.dv))
            self.steps.append(sympy.Eq(sympy.sympify('v'), sympy.Integral(rule.dv, rule.variable)))
            self.steps_to_expr(rule.v_step)
            if isinstance(self.steps[-1], sympy.Eq):
                v = self.steps[-1].rhs
            else:
                v = self.steps[-1]
            self.steps.append(sympy.Eq(sympy.sympify('v'), v))
            text_u = sympy.Symbol('u')
            text_v = sympy.Symbol('v')
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), text_u*text_v - sympy.Integral(text_v, text_u)))
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), rule.u*v - sympy.Integral(v*du)))
            self.steps_to_expr(rule.second_step)
            if isinstance(self.steps[-1], sympy.Eq):
                sec = self.steps[-1].rhs
            else:
                sec = self.steps[-1]
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), rule.u*v - sympy.Integral(v*du)))
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable),rule.u*v-sec))

        elif isinstance(rule, mi.RewriteRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.Integral(rule.rewritten, rule.variable)))
            self.steps_to_expr(rule.substep)

        elif isinstance(rule, mi.TrigRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.integrate(rule.integrand, rule.variable)))

        elif isinstance(rule, mi.PowerRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.integrate(rule.integrand, rule.variable)))

        elif isinstance(rule, mi.ReciprocalRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.integrate(rule.integrand, rule.variable)))
        
        elif isinstance(rule, mi.ConstantRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.integrate(rule.integrand, rule.variable)))
        
        elif isinstance(rule, mi.ExpRule):
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), sympy.integrate(rule.integrand, rule.variable)))

        elif isinstance(rule, mi.AlternativeRule):
            self.steps_to_expr(rule.alternatives[0])
        
        elif isinstance(rule, mi.URule):
            if show_preview:
                self.steps.append(sympy.Integral(rule.integrand, rule.variable))
            self.steps.append(sympy.Eq(rule.u_var, rule.u_func))
            self.steps.append(sympy.Eq(sympy.sympify('d'+str(rule.u_var)), sympy.diff(rule.u_func)*sympy.sympify('d'+str(rule.variable))))
            self.steps.append(sympy.Eq(sympy.sympify('d'+str(rule.variable)), sympy.sympify('d'+str(rule.u_var))/sympy.diff(rule.u_func)))
            self.steps_to_expr(rule.substep)
            if isinstance(self.steps[-1], sympy.Eq):
                substep = self.steps[-1].rhs
            else:
                substep = self.steps[-1]
            self.steps.append(sympy.Eq(sympy.Integral(rule.integrand, rule.variable), substep.subs(rule.u_var, rule.u_func)))
        
        else:
            raise UnsupportedIntegrationStep()