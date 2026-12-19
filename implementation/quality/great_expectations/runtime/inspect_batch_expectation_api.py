
import inspect
import great_expectations as gx

from great_expectations.expectations import (
    ExpectColumnValuesToBeBetween,
    ExpectColumnValuesToBeInSet,
    ExpectTableRowCountToEqual,
)

from great_expectations.core.expectation_suite import (
    ExpectationSuite,
)

print("GX_VERSION:", gx.__version__)

objects = {
    "ExpectationSuite": ExpectationSuite,
    "ExpectColumnValuesToBeBetween": ExpectColumnValuesToBeBetween,
    "ExpectColumnValuesToBeInSet": ExpectColumnValuesToBeInSet,
    "ExpectTableRowCountToEqual": ExpectTableRowCountToEqual,
}

for name, obj in objects.items():
    print("\nOBJECT:", name)

    try:
        print("SIGNATURE:", inspect.signature(obj))
    except Exception as exc:
        print("SIGNATURE_ERROR:", str(exc)[:200])

    for method_name in [
        "add_expectation",
        "run",
        "save",
    ]:
        method = getattr(obj, method_name, None)

        if method is not None:
            try:
                print(
                    method_name,
                    inspect.signature(method),
                )
            except Exception:
                print(method_name, "AVAILABLE")


print("\nDISCOVERING GX CLASS LOCATIONS")

for module_name in [
    "great_expectations.core.validation_definition",
    "great_expectations.checkpoint.checkpoint",
    "great_expectations.checkpoint",
    "great_expectations.core",
]:
    try:
        module = __import__(
            module_name,
            fromlist=["*"],
        )

        print("\nMODULE:", module_name)

        for class_name in [
            "ValidationDefinition",
            "Checkpoint",
        ]:
            cls = getattr(
                module,
                class_name,
                None,
            )

            if cls is not None:
                print("CLASS:", class_name)

                try:
                    print("SIGNATURE:", inspect.signature(cls))
                except Exception:
                    pass

                for method_name in [
                    "run",
                    "save",
                ]:
                    method = getattr(
                        cls,
                        method_name,
                        None,
                    )

                    if method is not None:
                        try:
                            print(
                                method_name,
                                inspect.signature(method),
                            )
                        except Exception:
                            print(method_name, "AVAILABLE")

    except Exception as exc:
        print(
            "MODULE_IMPORT_FAILED:",
            module_name,
            str(exc)[:250],
        )


print("\nGX_API_DISCOVERY_COMPLETE")
