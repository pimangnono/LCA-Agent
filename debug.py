###################### debug ########################################
                total_impacts = result.get_total_impacts()
                print(f"total_impacts: \n",
                    pd.DataFrame(
                        [
                            (impact.impact_category.name, impact.amount, impact.impact_category.ref_unit)
                            for impact in total_impacts
                        ],
                        columns=["Category", "Amount", "Unit"],
                    )
                )

                # returns list of flows that leave or enter the environment of the calculated system
                envi_contributions = result.get_envi_flows()
                print( "envi_contributions: \n",
                    pd.DataFrame(
                        [
                            (ef.is_input, ef.flow.name, ef.flow.category, ef.flow.ref_unit)
                            for ef in envi_contributions
                        ],
                        columns=["Is input?", "Flow", "Category", "Unit"],
                    )
                )

                # returns list of total aggregated quantity of each envi_flows of a product system
                get_total_flow = result.get_total_flows()
                print( "get_total_flows: \n",
                    pd.DataFrame(
                        [
                            (flow.envi_flow.flow.name, flow.envi_flow.flow.category, flow.amount, flow.envi_flow.flow.ref_unit)
                            for flow in get_total_flow
                        ],
                        columns=["Flow", "Category", "Amount", "Unit"],
                    )
                )

                # returns the direct impacts of a specific process within a calculated product system
                print("get_direct_impacts_of: \n")
                techflow = result.get_tech_flows() # return list of processes/product system in a calculated product system
                
                print("techflows: \n", 
                    pd.DataFrame(
                        [
                            (tf.provider.name, tf.provider.id, tf.provider.category)
                            for tf in techflow
                        ],
                        columns=["Name", "Id", "Category"],
                    )
                    )

                for i in techflow:
                    get_direct_impacts_of = result.get_direct_impacts_of(i)
                    print("processes: \n",
                        pd.DataFrame(
                                [
                                    (i.provider.name, i.provider.id, impact.impact_category.name, impact.amount, impact.impact_category.ref_unit)
                                    for impact in get_direct_impacts_of
                                ],
                                columns=["Process Name", "Process ID", "Method", "Amount", "Unit"],
                        )
                        )

                # returns the direct contribution of each process j in the system to the inventory result of a flow i
                # get_direct_interventions = result.get_direct_interventions_of(envi_contributions)
                # print(f"get_direct_interventions: {get_direct_interventions}")

                # #amount gi of each intervention flow i that crosses the boundary to the environment related to the final demand of product system
                # for ef in envi_contributions:
                #     get_total_flow_value = result.get_total_flow_value_of(ef.flow)
                #     print(f"get_total_flow_value: {get_total_flow_value}")

                #     # print("get_total_flow_value:",
                #     #     pd.DataFrame(
                #     #         [
                #     #             (flow.envi_flow.flow.name, flow.envi_flow.flow.category, flow.amount, flow.envi_flow.flow.ref_unit)
                #     #             for flow in get_total_flow_value
                #     #         ],
                #     #         columns=["Flow", "Category", "Amount", "Unit"],
                #     #     )
                #     # )

                # # for each process j in the product system the total inventory result for a flow j at this point in the supply chain including the direct, upstream, and downstream (related to waste treatment) contributions
                # get_flow_impacts = result.get_flow_impacts_of(envi_contributions)
                # #print(f"get_flow_impacts: {get_flow_impacts}")
                # print("get_flow_impacts:",
                #     pd.DataFrame(
                #         [
                #             (flow.name, flow.category, flow.amount, flow.ref_unit)
                #             for flow in get_flow_impacts
                #         ],
                #         columns=["Flow", "Category", "Amount", "Unit"],
                #     )
                # )

                    

                

                # # returns the direct intervention flows related to the production of a product (or treatment of a waste) of a process j in order to fulfill the demand of the product system.
                # get_direct_flow_of = result.get_direct_flow_of(envi_contributions)
                # print(f"get_direct_flow_of: {get_direct_flow_of}")


                # flow_contributions = result.get_total_flow_of(envi_contributions)
                # print(f"get_flow_contributions: {flow_contributions}")

                ######################################################################

                #self._print_raw_result(inventory)
                self._print_raw_result(total_impacts)

                #formatted_result = self._format_result(inventory, project_name, final_process_name)
                # formatted_result = self._format_result(
                #     total_impacts,
                #     envi_contributions,
                #     flow_contributions,
                #     project_name,
                #     final_process_name
                # )

                formatted_result = self._format_result(
                    result, 
                    project_name,
                    final_process_name
                )
                result.dispose()
                return formatted_result