"""Exercise the two entry points with local, synthetic data only."""
import asyncio
import json
import os
from unittest.mock import patch

os.environ.update(AZURE_TENANT_ID="example.invalid", AZURE_CLIENT_ID="demo",
                  AZURE_CLIENT_SECRET="fixture", MODEL_DEPLOYMENT_NAME="demo",
                  AZURE_OPENAI_ENDPOINT="https://example.invalid", AZURE_OPENAI_API_KEY="fixture",
                  INTUNE_ENABLE_DEVICE_ACTIONS="0", PYTHON_DOTENV_DISABLED="1")
with patch("socket.socket.connect", side_effect=AssertionError("Unexpected network access")):
    import main
    import main_agent_framework as framework

    assert all(name.startswith("get_") for name in main.TOOL_FUNCTIONS)
    assert {tool.name for tool in framework.ALL_TOOLS} == set(main.TOOL_FUNCTIONS)
    with patch("intune_tools.client.get_devices", return_value={"value": [{}, {}]}):
        result = main.execute_tool("get_device_count", {})
        assert json.loads(result) == {"total": 2}
        print(result)
    with patch("builtins.input", return_value="quit"):
        main.main()
        asyncio.run(framework.main())
