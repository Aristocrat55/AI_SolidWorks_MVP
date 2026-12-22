"""
Будущая схема результата анализа чертежа.
На первом этапе используется только как проектный контракт.
Не передавайте этот JSON в SOLIDWORKS до реализации валидации.
"""

CAD_PLAN_EXAMPLE = {
    "schema_version": "0.1",
    "units": "mm",
    "part_name": "ExamplePart",
    "features": [
        {
            "type": "extrude",
            "sketch_plane": "Front Plane",
            "profile": {
                "type": "rectangle",
                "width": 100.0,
                "height": 60.0
            },
            "depth": 20.0
        }
    ],
    "needs_user_confirmation": True,
    "uncertainties": []
}
