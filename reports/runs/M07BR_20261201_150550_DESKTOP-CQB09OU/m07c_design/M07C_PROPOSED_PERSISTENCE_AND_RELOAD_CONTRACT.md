# M07C Proposed Persistence & Reload Contract

Persist full PyTorch `state_dict`, buffers, `mu_train`, `sigma_train`, input/SNV contracts, config/arch/membership/aug hashes, and reload-probe numerical diff (`<= 1e-5` µm) before scientific inference. Scientific inference must execute from the reloaded artifact.
